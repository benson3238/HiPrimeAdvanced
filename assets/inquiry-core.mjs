/* CHONEX B09 request validation and retry state. No persistent browser storage. */
const CNX_LANGS = ["zh-TW","en","ja"];
const CNX_PRODUCTS = ["generator","microgrid","rental","charging","motor","uav-power","other"];
const CNX_PURPOSES = ["quote","rental","evaluation","oem","partner","datasheet","other"];
function fail_(code){throw new Error(code)}

function validKeys_(obj,keys){
  return obj!==null && typeof obj==="object" && !Array.isArray(obj) && Object.keys(obj).every(k=>keys.includes(k));
}

function parseJson_(s,code){try{return JSON.parse(s)}catch(_){fail_(code)}}

function textField_(p,k,max,required,multiline){
  const v=p[k]===undefined?"":p[k];
  if(typeof v!=="string" || v.length>max || /[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/.test(v))fail_("INVALID_INPUT");
  if(!multiline && /[\r\n\t]/.test(v))fail_("INVALID_INPUT");
  const t=v.replace(/\r\n?/g,"\n").trim();
  if(required&&!t)fail_("INVALID_INPUT");
  return t;
}

function uuid_(s){return typeof s==="string" && /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(s)}

function normalize_(p,mode){
  const keys=["requestId","lang","company","country","name","email","product","purposes","message","when","qty","phone"];
  if(!validKeys_(p,keys)||!uuid_(p.requestId)||!CNX_LANGS.includes(p.lang)||!CNX_PRODUCTS.includes(p.product))fail_("INVALID_INPUT");
  if(!Array.isArray(p.purposes)||p.purposes.length<1||p.purposes.length>CNX_PURPOSES.length||p.purposes.some(x=>!CNX_PURPOSES.includes(x)))fail_("INVALID_INPUT");
  const email=textField_(p,"email",254,true,false);
  if(!/^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)+$/.test(email)||email.split("@")[0].length>64||email.split("@")[0].includes("..")||email.startsWith(".")||email.split("@")[0].endsWith("."))fail_("INVALID_INPUT");
  if(mode==="test"&&!/\.invalid$/i.test(email))fail_("TEST_ONLY");
  if(mode==="production"&&/\.invalid$/i.test(email))fail_("INVALID_INPUT");
  const path=p.lang==="en"?"/en/contact/":p.lang==="ja"?"/jp/contact/":"/contact/";
  return {requestId:p.requestId.toLowerCase(),lang:p.lang,company:textField_(p,"company",160,true,false),country:textField_(p,"country",100,true,false),name:textField_(p,"name",100,true,false),email:email,product:p.product,purposes:CNX_PURPOSES.filter(x=>p.purposes.includes(x)).join("|"),message:textField_(p,"message",2500,false,true),when:textField_(p,"when",120,false,false),qty:textField_(p,"qty",120,false,false),phone:textField_(p,"phone",80,false,false),source:"https://cnxpwr.com"+path};
}


function previewAllowed_(config,actualOrigin){
  return !!config&&config.mode==="test"&&typeof config.origin==="string"&&/^https:\/\/[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$/.test(config.origin)&&!config.origin.includes("..")&&!["https://cnxpwr.com","https://www.cnxpwr.com"].includes(config.origin)&&config.origin===actualOrigin&&CNX_LANGS.includes(config.lang)&&typeof config.siteKey==="string"&&/^[A-Za-z0-9_-]{1,200}$/.test(config.siteKey);
}

function productionAllowed_(config,origin){
  return !!config&&config.mode==="production"&&origin==="https://cnxpwr.com"&&config.origin===origin&&
    CNX_LANGS.includes(config.lang)&&typeof config.siteKey==="string"&&/^0x[A-Za-z0-9_-]{16,62}$/.test(config.siteKey);
}

function preparePreview_(raw,id,lang){return prepare_(raw,id,lang,"test")}

function prepare_(raw,id,lang,mode){
  if(!validKeys_(raw,["lang","company","country","name","email","product","purposes","message","when","qty","phone"])||raw.lang!==lang)fail_("INVALID_INPUT");
  const {source,...normalized}=normalize_({...raw,requestId:id},mode);
  normalized.purposes=Object.freeze(normalized.purposes.split("|"));
  return Object.freeze(normalized);
}

function classifyReceipt_(res){
  const v=res&&res.body,s=res&&res.status;
  if(s===200&&validKeys_(v,["ok","inquiryId","duplicate"])&&Object.keys(v).length===3&&v.ok===true&&typeof v.inquiryId==="string"&&/^CNX-RFQ-\d{8}-\d{4}$/.test(v.inquiryId)&&typeof v.duplicate==="boolean")return {kind:"received",id:v.inquiryId,duplicate:v.duplicate};
  if(s===409&&v&&v.ok===false&&v.code==="REQUEST_CONFLICT")return {kind:"conflict",code:"REQUEST_CONFLICT"};
  const known={400:["INVALID_INPUT","INVALID_REQUEST"],403:["VERIFICATION_FAILED","ORIGIN_DENIED"],413:["PAYLOAD_TOO_LARGE"],415:["INVALID_CONTENT_TYPE"],429:["RATE_LIMITED"],503:["VERIFICATION_UNAVAILABLE"]};
  if(v&&v.ok===false&&known[s]&&known[s].includes(v.code))return {kind:"rejected",code:v.code};
  return {kind:"unknown",code:"RECEIPT_UNKNOWN"};
}

function createInquiryClient_(config,actualOrigin,io){
  const enabled=previewAllowed_(config,actualOrigin)||productionAllowed_(config,actualOrigin);
  let snapshot=null,busy=false,done=false,uncertain=false,conflict=false;
  let state;
  function show(phase,code="",receiptId=""){
    state=Object.freeze({phase,code,receiptId,requestId:snapshot?snapshot.requestId:"",locked:["verifying","submitting","uncertain","conflict","received"].includes(phase),canSubmit:enabled&&["ready","uncertain"].includes(phase)});
    io.render(state);
  }
  function failed(code,mayHaveSaved){
    uncertain=uncertain||mayHaveSaved;
    if(uncertain)show("uncertain","RECEIPT_UNKNOWN");
    else{snapshot=null;show("ready",code)}
  }
  async function submit(){
    if(!enabled||busy||done||conflict)return false;
    busy=true;
    try{
      if(!snapshot){
        try{
          const raw=io.collect();
          if(!raw){show("ready","INVALID_INPUT");return false}
          snapshot=prepare_(raw,io.uuid(),config.lang,config.mode);
        }catch(e){snapshot=null;show("ready",e&&e.message==="TEST_ONLY"?"TEST_ONLY":"INVALID_INPUT");return false}
      }
      show("verifying");
      let token;
      try{
        token=await io.challenge(snapshot.requestId);
        if(typeof token!=="string"||!token||token.length>2048||/[\x00-\x20\x7f]/.test(token))throw Error("verification");
      }catch(_){failed("VERIFICATION_FAILED",false);return false}
      show("submitting");
      let res;
      try{res=await io.post({...snapshot,purposes:[...snapshot.purposes],turnstileToken:token})}
      catch(_){failed("RECEIPT_UNKNOWN",true);return false}
      const outcome=classifyReceipt_(res);
      if(outcome.kind==="received"){
        done=true;uncertain=false;show("received","",outcome.id);return true;
      }
      if(outcome.kind==="conflict"){
        conflict=true;uncertain=true;show("conflict","REQUEST_CONFLICT");return false;
      }
      failed(outcome.code,outcome.kind==="unknown");return false;
    }finally{
      busy=false;
      if(io.cleanup)try{io.cleanup()}catch(_){}
    }
  }
  show(enabled?"ready":"disabled");
  return Object.freeze({submit,getState:()=>state});
}

export {productionAllowed_,previewAllowed_,preparePreview_,classifyReceipt_,createInquiryClient_};
