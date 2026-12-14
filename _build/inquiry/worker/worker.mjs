/* CHONEX B09 Worker relay V1.0 — source only; disabled by default. */
/* Pure payload validator is kept in sync with Apps Script Code.gs. */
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


function reply_(status,code,extra={}){
  return {status,body:code?{ok:false,code,...extra}:{ok:true,...extra}};
}

function configRelay_(env){
  if(!["test","production"].includes(env.CNX_RELAY_MODE))fail_("DISABLED");
  const origin=env.CNX_ORIGIN;
  if(typeof origin!=="string"||!/^https:\/\/[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$/.test(origin)||origin.includes(".."))fail_("CONFIG_INVALID");
  if(env.CNX_RELAY_MODE==="production"&&origin!=="https://cnxpwr.com")fail_("CONFIG_INVALID");
  if(env.CNX_RELAY_MODE==="test"&&["https://cnxpwr.com","https://www.cnxpwr.com"].includes(origin))fail_("CONFIG_INVALID");
  if(typeof env.CNX_APP_SCRIPT_URL!=="string"||!/^https:\/\/script\.google\.com\/macros\/s\/[A-Za-z0-9_-]+\/exec$/.test(env.CNX_APP_SCRIPT_URL))fail_("CONFIG_INVALID");
  if(env.CNX_RELAY_MODE==="production"&&!/^0x[A-Za-z0-9_-]{16,62}$/.test(env.CNX_PUBLIC_SITE_KEY||""))fail_("CONFIG_INVALID");
  if(env.CNX_RELAY_MODE==="production"&&/^[123]x0{8,}/.test(env.TURNSTILE_SECRET_KEY||""))fail_("CONFIG_INVALID");
  if(typeof env.CNX_RELAY_SECRET!=="string"||env.CNX_RELAY_SECRET.length<32||typeof env.TURNSTILE_SECRET_KEY!=="string"||!env.TURNSTILE_SECRET_KEY.trim())fail_("CONFIG_INVALID");
  for(const k of ["CNX_IP_LIMITER","CNX_RECIPIENT_LIMITER","CNX_TOTAL_LIMITER"]){
    if(!env[k]||typeof env[k].limit!=="function")fail_("CONFIG_INVALID");
  }
  return {mode:env.CNX_RELAY_MODE,origin,hostname:origin.slice(8),secret:env.CNX_RELAY_SECRET,turnstile:env.TURNSTILE_SECRET_KEY,backend:env.CNX_APP_SCRIPT_URL};
}

function payloadRelay_(raw,mode){
  const data=parseJson_(raw,"INVALID_REQUEST");
  if(!validKeys_(data,["requestId","lang","company","country","name","email","product","purposes","message","when","qty","phone","turnstileToken"]))fail_("INVALID_INPUT");
  const token=data.turnstileToken;
  if(typeof token!=="string"||token.length<1||token.length>2048||/[\x00-\x20\x7f]/.test(token))fail_("VERIFICATION_FAILED");
  const {turnstileToken,...p}=data;
  if(typeof p.requestId!=="string"||p.requestId!==p.requestId.toLowerCase())fail_("INVALID_INPUT");
  const {source,...normalized}=normalize_(p,mode);
  return {token,payload:{...normalized,purposes:normalized.purposes.split("|")}};
}

function backendResult_(v){
  if(!v||typeof v!=="object"||Array.isArray(v))return reply_(503,"RECEIPT_UNKNOWN");
  if(v.ok===true&&Object.keys(v).length===3&&typeof v.inquiryId==="string"&&/^CNX-RFQ-\d{8}-\d{4}$/.test(v.inquiryId||"")&&typeof v.duplicate==="boolean")
    return reply_(200,null,{inquiryId:v.inquiryId,duplicate:v.duplicate});
  if(v.ok===false){
    if(v.code==="REQUEST_CONFLICT")return reply_(409,"REQUEST_CONFLICT");
    if(["INVALID_INPUT","TEST_ONLY","INVALID_REQUEST"].includes(v.code))return reply_(400,"INVALID_INPUT");
    if(v.code==="BUSY")return reply_(503,"TEMPORARILY_UNAVAILABLE");
    if(v.code==="READBACK_FAILED"||v.code==="BACKEND_ERROR")return reply_(503,"RECEIPT_UNKNOWN");
    if(["CAPACITY","SCHEMA_MISMATCH","DATA_INTEGRITY","UNAUTHORIZED","WRONG_ACCOUNT","CONFIG_INVALID","DISABLED"].includes(v.code))
      return reply_(503,"TEMPORARILY_UNAVAILABLE");
  }
  return reply_(503,"RECEIPT_UNKNOWN");
}

async function relay_(req,env,io){
  if(req.path!=="/api/inquiry"||req.search)return reply_(404,"NOT_FOUND");
  if(req.method!=="POST")return reply_(405,"METHOD_NOT_ALLOWED");
  let cfg;
  try{cfg=configRelay_(env)}catch(_){return reply_(503,"TEMPORARILY_UNAVAILABLE")}
  if(cfg.mode==="production"&&env.CNX_ENABLE_UI!=="true")return reply_(503,"TEMPORARILY_UNAVAILABLE");
  if(req.urlOrigin!==cfg.origin||req.origin!==cfg.origin)return reply_(403,"ORIGIN_DENIED");
  if(!/^application\/json(?:\s*;\s*charset\s*=\s*utf-8)?$/i.test(req.contentType||""))return reply_(415,"INVALID_CONTENT_TYPE");
  if(req.contentLength!==null&&req.contentLength!==undefined&&req.contentLength!==""){
    if(!/^\d+$/.test(req.contentLength))return reply_(400,"INVALID_REQUEST");
    if(Number(req.contentLength)>24576)return reply_(413,"PAYLOAD_TOO_LARGE");
  }
  if(typeof req.ip!=="string"||!/^[0-9a-f:.]{3,45}$/i.test(req.ip))return reply_(403,"ORIGIN_DENIED");
  let data;
  try{
    const key=await io.sign("rate:ip\n"+req.ip,cfg.secret);
    if(!(await env.CNX_IP_LIMITER.limit({key})).success)return reply_(429,"RATE_LIMITED");
  }catch(_){return reply_(503,"TEMPORARILY_UNAVAILABLE")}
  try{data=payloadRelay_(await io.readRequest(),cfg.mode)}
  catch(e){
    if(e.message==="PAYLOAD_TOO_LARGE")return reply_(413,"PAYLOAD_TOO_LARGE");
    if(e.message==="VERIFICATION_FAILED")return reply_(403,"VERIFICATION_FAILED");
    return reply_(400,"INVALID_INPUT");
  }
  let verified;
  try{verified=await io.verify({secret:cfg.turnstile,response:data.token,remoteip:req.ip})}
  catch(_){return reply_(503,"VERIFICATION_UNAVAILABLE")}
  if(!verified||verified.success!==true){
    if(verified&&Array.isArray(verified["error-codes"])&&verified["error-codes"].some(c=>["missing-input-secret","invalid-input-secret","internal-error"].includes(c)))
      return reply_(503,"VERIFICATION_UNAVAILABLE");
    return reply_(403,"VERIFICATION_FAILED");
  }
  if(verified.hostname!==cfg.hostname||verified.action!=="cnx_inquiry"||verified.cdata!==data.payload.requestId)
    return reply_(403,"VERIFICATION_FAILED");
  try{
    const key=await io.sign("rate:recipient\n"+data.payload.email.toLowerCase(),cfg.secret);
    if(!(await env.CNX_RECIPIENT_LIMITER.limit({key})).success)return reply_(429,"RATE_LIMITED");
    if(!(await env.CNX_TOTAL_LIMITER.limit({key:"cnx-inquiry"})).success)return reply_(429,"RATE_LIMITED");
  }catch(_){return reply_(503,"TEMPORARILY_UNAVAILABLE")}
  try{
    const ts=io.now(),body=JSON.stringify(data.payload);
    const sig=await io.sign(String(ts)+"\n"+body,cfg.secret);
    const envelope=JSON.stringify({v:1,ts,body,sig});
    return backendResult_(await io.backend(cfg.backend,envelope));
  }catch(_){return reply_(503,"RECEIPT_UNKNOWN")}
}

async function signRelay_(message,secret){
  const enc=new TextEncoder();
  const key=await crypto.subtle.importKey("raw",enc.encode(secret),{name:"HMAC",hash:"SHA-256"},false,["sign"]);
  const sig=await crypto.subtle.sign("HMAC",key,enc.encode(message));
  return Array.from(new Uint8Array(sig),b=>b.toString(16).padStart(2,"0")).join("");
}

async function limitedText_(res,max){
  const len=res.headers.get("content-length");
  if(len!==null&&(!/^\d+$/.test(len)||Number(len)>max))fail_("PAYLOAD_TOO_LARGE");
  if(!res.body||typeof res.body.getReader!=="function")fail_("INVALID_REQUEST");
  const reader=res.body.getReader(),chunks=[];let total=0;
  try{
    while(true){
      const part=await reader.read();
      if(part.done)break;
      if(!(part.value instanceof Uint8Array))fail_("INVALID_REQUEST");
      total+=part.value.byteLength;
      if(total>max)fail_("PAYLOAD_TOO_LARGE");
      chunks.push(part.value);
    }
  }catch(e){
    try{await reader.cancel()}catch(_){}
    throw e;
  }finally{reader.releaseLock()}
  const bytes=new Uint8Array(total);let offset=0;
  for(const chunk of chunks){bytes.set(chunk,offset);offset+=chunk.byteLength}
  return new TextDecoder("utf-8",{fatal:true,ignoreBOM:false}).decode(bytes);
}

async function jsonResponse_(res,max){
  if(res.status!==200||!/^application\/json(?:\s*;.*)?$/i.test(res.headers.get("content-type")||""))fail_("UPSTREAM_INVALID");
  return parseJson_(await limitedText_(res,max),"UPSTREAM_INVALID");
}

async function withTimeout_(ms,fn){
  const ctrl=new AbortController();const timer=setTimeout(()=>ctrl.abort(),ms);
  try{return await fn(ctrl.signal)}finally{clearTimeout(timer)}
}

// Older Workers reject redirect:error before making a network request.
// Manual redirects preserve the block: jsonResponse_ only accepts status 200.
async function verifyHttp_(fetcher,data){
  return withTimeout_(8000,async signal=>{
    const res=await fetcher("https://challenges.cloudflare.com/turnstile/v0/siteverify",{method:"POST",redirect:"manual",headers:{"Content-Type":"application/json"},body:JSON.stringify(data),signal});
    return jsonResponse_(res,8192);
  });
}

async function backendHttp_(fetcher,url,envelope){
  return withTimeout_(25000,async signal=>{
    let res=await fetcher(url,{method:"POST",redirect:"manual",headers:{"Content-Type":"application/json"},body:envelope,signal});
    if(res.status===302||res.status===303){
      const location=res.headers.get("location")||"";
      if(!/^https:\/\/script\.googleusercontent\.com\/macros\/echo\?[^\s#]+$/.test(location))fail_("UPSTREAM_REDIRECT_DENIED");
      if(res.body)try{await res.body.cancel()}catch(_){}
      res=await fetcher(location,{method:"GET",redirect:"manual",signal});
    }
    return jsonResponse_(res,8192);
  });
}

async function fetchRelay_(request,env){
  const url=new URL(request.url);
  const get=k=>request.headers.get(k);
  const req={path:url.pathname,search:url.search,urlOrigin:url.origin,method:request.method,origin:get("Origin"),contentType:get("Content-Type"),contentLength:get("Content-Length"),ip:get("CF-Connecting-IP")};
  // Only a public site key is exposed. Missing bindings or a disabled private
  // switch leave the existing mailto flow untouched, including during rollback.
  if(req.path==="/api/inquiry/config"&&req.method==="GET"&&!req.search){
    let body={enabled:false};
    try{
      const cfg=configRelay_(env);
      const key=env.CNX_PUBLIC_SITE_KEY;
      if(cfg.mode==="production"&&url.origin===cfg.origin&&env.CNX_ENABLE_UI==="true"&&
         typeof key==="string"&&/^0x[A-Za-z0-9_-]{16,62}$/.test(key)){
        body={enabled:true,siteKey:key};
      }
    }catch(_){}
    return Response.json(body,{headers:{"Cache-Control":"no-store","X-Content-Type-Options":"nosniff"}});
  }
  const out=await relay_(req,env,{now:()=>Date.now(),sign:signRelay_,readRequest:()=>limitedText_(request,24576),verify:data=>verifyHttp_(fetch,data),backend:(url,envelope)=>backendHttp_(fetch,url,envelope)});
  const headers={"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store","X-Content-Type-Options":"nosniff","Referrer-Policy":"no-referrer"};
  if(out.status===405)headers.Allow="POST";
  if(out.status===429)headers["Retry-After"]="60";
  return new Response(JSON.stringify(out.body),{status:out.status,headers});
}

export {relay_,signRelay_,limitedText_,verifyHttp_,backendHttp_,fetchRelay_};
export default {fetch:fetchRelay_};
