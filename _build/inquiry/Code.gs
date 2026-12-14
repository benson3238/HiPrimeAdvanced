/* CHONEX B09 Apps Script backend V1.0. Not deployed. All runtime secrets and target IDs are private Script Properties. */
const CNX_HEADERS = ["詢價編號","收件時間（UTC+8）","語系","公司名稱","國家／地區","聯絡人","Email","產品","聯絡目的","需求說明","預計採購時間","預計需求數量","電話","主責人","處理狀態","下次追蹤日期","最後處理時間","通知狀態","客戶確認信狀態","來源頁面","請求識別碼","異常／處理紀錄","報價／商機編號"];
const CNX_LANGS = ["zh-TW","en","ja"];
const CNX_PRODUCTS = ["generator","microgrid","rental","charging","motor","uav-power","other"];
const CNX_PURPOSES = ["quote","rental","evaluation","oem","partner","datasheet","other"];
const CNX_REPLY = "benson@worldwidetw.com";
const CNX_TAB = "01 詢價主檔";
const CNX_PROD_TITLE = "崇瀚動能_CHONEX_官網詢價主檔_V1.0";
const CNX_TEST_TITLE = "崇瀚動能_CHONEX_官網詢價測試_V1.0";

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

function equalHex_(a,b){
  if(typeof a!=="string"||typeof b!=="string"||!(/^[0-9a-f]{64}$/.test(a))||!(/^[0-9a-f]{64}$/.test(b)))return false;
  let d=0;for(let i=0;i<64;i++)d|=a.charCodeAt(i)^b.charCodeAt(i);return d===0;
}

function auth_(raw,now,sign){
  if(typeof raw!=="string"||raw.length>24000)fail_("INVALID_REQUEST");
  const e=parseJson_(raw,"INVALID_REQUEST");
  if(!validKeys_(e,["v","ts","body","sig"])||Object.keys(e).length!==4||e.v!==1||!Number.isSafeInteger(e.ts)||Math.abs(now-e.ts)>120000||typeof e.body!=="string"||e.body.length>16000||typeof e.sig!=="string")fail_("UNAUTHORIZED");
  if(!equalHex_(e.sig,sign(String(e.ts)+"\n"+e.body)))fail_("UNAUTHORIZED");
  return parseJson_(e.body,"INVALID_INPUT");
}

function dateKey_(ms){return new Date(ms+8*3600000).toISOString().slice(0,10).replace(/-/g,"")}

function serial_(ms){return ms/86400000+25569+8/24}

function str_(v){return v===null||v===undefined?"":String(v)}

function padRow_(r){return Array.from({length:23},(_,i)=>r[i]===undefined||r[i]===null?"":r[i])}

function sameRow_(expected,actual){
  if(!Array.isArray(actual))return false;
  const a=padRow_(actual);
  return expected.every((v,i)=>typeof v==="number"?typeof a[i]==="number"&&Math.abs(v-a[i])<1e-8:v===a[i]);
}

function samePayload_(r,p){
  const pairs=[[2,p.lang],[3,p.company],[4,p.country],[5,p.name],[6,p.email],[7,p.product],[8,p.purposes],[9,p.message],[10,p.when],[11,p.qty],[12,p.phone],[19,p.source],[20,p.requestId]];
  return pairs.every(([i,v])=>str_(r[i])===v);
}

function inspectRows_(rows,requestId,key){
  if(!Array.isArray(rows)||JSON.stringify(rows[0]||[])!==JSON.stringify(CNX_HEADERS))fail_("SCHEMA_MISMATCH");
  let hit=null,max=0;const ids=new Set(),requests=new Set();
  for(let i=1;i<rows.length;i++){
    const r=rows[i]||[];
    if(r.every(x=>x===""||x===null||x===undefined))continue;
    const id=str_(r[0]),rid=str_(r[20]);
    if(!/^CNX-RFQ-\d{8}-\d{4}$/.test(id)||!uuid_(rid)||rid!==rid.toLowerCase()||ids.has(id)||requests.has(rid))fail_("DATA_INTEGRITY");
    ids.add(id);requests.add(rid);
    if(id.startsWith("CNX-RFQ-"+key+"-"))max=Math.max(max,Number(id.slice(-4)));
    if(rid===requestId)hit={index:i+1,row:r};
  }
  return {hit,max};
}

function row_(p,id,ms){return [id,serial_(ms),p.lang,p.company,p.country,p.name,p.email,p.product,p.purposes,p.message,p.when,p.qty,p.phone,"Benson","新詢價","","","待通知","待寄送",p.source,p.requestId,"",""]}

function notificationMessage_(kind,p,id){
  if(kind==="manager")return {to:CNX_REPLY,subject:"[CHONEX] 新詢價 "+id,body:"已建立詢價編號："+id+"\n語系："+p.lang+"\n產品分類："+p.product+"\n請登入崇瀚獨立詢價主檔確認及處理。"};
  const messages={
    "zh-TW":["CHONEX 詢價收件確認","已收到您的詢價。參考編號："+id+"。此信僅確認收件，不代表接受訂單或承諾交付。"],
    "en":["CHONEX inquiry received","Your inquiry has been received. Reference: "+id+". This confirms receipt only; it is not order acceptance or a delivery commitment."],
    "ja":["CHONEX お問い合わせ受付","お問い合わせを受け付けました。受付番号："+id+"。本メールは受付の確認であり、受注や納入の確約ではありません。"]
  };
  const m=messages[p.lang];return {to:p.email,subject:m[0]+" "+id,body:m[1],replyTo:CNX_REPLY};
}

function notify_(store,mail,index,p,id,cfg){
  // Never automatically re-send an existing inquiry, even if delivery is uncertain.
  let manager="待通知",customer="待寄送";const errors=[];
  if(cfg.mode==="test")return;
  for(const k of ["manager","customer"]){
    if(!(k==="manager"?cfg.sendManager:cfg.sendCustomer))continue;
    let s="成功";
    try{mail(notificationMessage_(k,p,id))}catch(_){s="失敗";errors.push(k==="manager"?"MANAGER_MAIL_FAILED":"CUSTOMER_MAIL_FAILED")}
    if(k==="manager")manager=s;else customer=s;
  }
  if(manager!=="待通知"||customer!=="待寄送"){
    // A crash between send and status update leaves a pending record for MANUAL reconciliation.
    // MailApp success means accepted by the sending service, not confirmed delivery.
    try{store.status(index,manager,customer,errors.join("|"))}catch(_){/* receipt is already persisted; no retry of mail here */}
  }
}

function process_(p,ms,cfg,deps){
  const store=deps.open(cfg);
  const rows=store.list(),key=dateKey_(ms);
  const state=inspectRows_(rows,p.requestId,key);
  if(state.hit){
    if(!samePayload_(state.hit.row,p))fail_("REQUEST_CONFLICT");
    return {ok:true,inquiryId:str_(state.hit.row[0]),duplicate:true};
  }
  if(state.max>=9999)fail_("CAPACITY");
  const id="CNX-RFQ-"+key+"-"+String(state.max+1).padStart(4,"0");
  const index=rows.length+1;
  if(index>store.capacity)fail_("CAPACITY");
  const record=row_(p,id,ms);
  store.write(index,record);
  if(!sameRow_(record,store.read(index)))fail_("READBACK_FAILED");
  notify_(store,deps.mail,index,p,id,cfg);
  return {ok:true,inquiryId:id,duplicate:false};
}

function handle_(raw,cfg,deps){
  const allowed=["INVALID_REQUEST","UNAUTHORIZED","INVALID_INPUT","TEST_ONLY","DISABLED","WRONG_ACCOUNT","BUSY","SCHEMA_MISMATCH","DATA_INTEGRITY","REQUEST_CONFLICT","CAPACITY","READBACK_FAILED","CONFIG_INVALID"];
  try{
    if(!["test","production"].includes(cfg.mode))fail_("DISABLED");
    if(typeof cfg.owner!=="string"||!cfg.owner||deps.owner()!==cfg.owner)fail_("WRONG_ACCOUNT");
    if(typeof cfg.sheetId!=="string"||!cfg.sheetId||typeof cfg.secret!=="string"||cfg.secret.length<32)fail_("CONFIG_INVALID");
    const now=deps.now();
    const p=normalize_(auth_(raw,now,txt=>deps.sign(txt,cfg.secret)),cfg.mode);
    return deps.lock(()=>process_(p,now,cfg,deps));
  }catch(e){const c=e&&e.message;return {ok:false,code:allowed.includes(c)?c:"BACKEND_ERROR"}}
}

function config_(){
  const p=PropertiesService.getScriptProperties();
  return {mode:p.getProperty("CNX_MODE")||"disabled",owner:p.getProperty("CNX_OWNER_EMAIL")||"",sheetId:p.getProperty("CNX_SHEET_ID")||"",secret:p.getProperty("CNX_RELAY_SECRET")||"",sendManager:p.getProperty("CNX_SEND_MANAGER")==="true",sendCustomer:p.getProperty("CNX_SEND_CUSTOMER")==="true"};
}

function signGas_(msg,secret){
  return Utilities.computeHmacSha256Signature(msg,secret,Utilities.Charset.UTF_8).map(b=>(b&255).toString(16).padStart(2,"0")).join("");
}

function storeGas_(cfg){
  const m=Sheets.Spreadsheets.get(cfg.sheetId,{fields:"properties(title,timeZone),sheets(properties(title,gridProperties(rowCount,columnCount)))"});
  const expected=cfg.mode==="test"?CNX_TEST_TITLE:CNX_PROD_TITLE;
  if(!m.properties||m.properties.title!==expected||m.properties.timeZone!=="Asia/Taipei")fail_("SCHEMA_MISMATCH");
  const sheet=(m.sheets||[]).find(s=>s.properties&&s.properties.title===CNX_TAB);
  if(!sheet||!sheet.properties.gridProperties)fail_("SCHEMA_MISMATCH");
  const g=sheet.properties.gridProperties;
  if(g.columnCount<23||g.rowCount<2||g.rowCount>10000)fail_("CAPACITY");
  const a="'"+CNX_TAB+"'!";
  const get=r=>Sheets.Spreadsheets.Values.get(cfg.sheetId,a+r,{valueRenderOption:"UNFORMATTED_VALUE",dateTimeRenderOption:"SERIAL_NUMBER"}).values||[];
  const put=(r,values)=>Sheets.Spreadsheets.Values.update({values:[values]},cfg.sheetId,a+r,{valueInputOption:"RAW"});
  return {
    capacity:g.rowCount,
    list:()=>get("A1:W"+g.rowCount),
    write:(i,row)=>put("A"+i+":W"+i,row),
    read:i=>get("A"+i+":W"+i)[0]||[],
    status:(i,manager,customer,issue)=>{
      Sheets.Spreadsheets.Values.batchUpdate({valueInputOption:"RAW",data:[{range:a+"R"+i+":S"+i,values:[[manager,customer]]},{range:a+"V"+i,values:[[issue]]}]},cfg.sheetId);
      const r=get("A"+i+":W"+i)[0]||[];
      if(str_(r[17])!==manager||str_(r[18])!==customer||str_(r[21])!==issue)fail_("READBACK_FAILED");
    }
  };
}

let heldWriterLock_=null;
function lockGas_(f){
  const l=LockService.getScriptLock();
  if(!l.tryLock(10000))fail_("BUSY");
  heldWriterLock_=l;
  try{return f()}finally{heldWriterLock_=null;l.releaseLock()}
}

// Called while the single writer holds the project lock. A send attempt consumes
// quota before handoff, even when the provider's result is uncertain.
function reserveMail_(props,ms){
  const limit=props.getProperty("CNX_DAILY_MAIL_LIMIT")||"";
  if(!/^[1-9][0-9]{0,2}$/.test(limit)||Number(limit)>50)fail_("MAIL_DISABLED");
  const key=dateKey_(ms);
  const prior=props.getProperty("CNX_MAIL_USAGE");
  const entry=prior===null?{day:key,count:0}:parseJson_(prior,"MAIL_QUOTA");
  if(!entry||typeof entry.day!=="string"||!/^\d{8}$/.test(entry.day)||entry.day>key||
     !Number.isInteger(entry.count)||entry.count<0)fail_("MAIL_QUOTA");
  const count=key===entry.day?entry.count:0;
  if(count>=Number(limit))fail_("MAIL_QUOTA");
  const next=JSON.stringify({day:key,count:count+1});
  props.setProperty("CNX_MAIL_USAGE",next);
  if(props.getProperty("CNX_MAIL_USAGE")!==next)fail_("MAIL_QUOTA");
}
function mailGas_(m){
  if(!heldWriterLock_||!heldWriterLock_.hasLock())fail_("MAIL_LOCK");
  if(MailApp.getRemainingDailyQuota()<1)fail_("MAIL_QUOTA");
  reserveMail_(PropertiesService.getScriptProperties(),Date.now());
  MailApp.sendEmail(m);
}

function json_(o){return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON)}

function doGet(){return json_({ok:false,code:"METHOD_NOT_ALLOWED"})}

function doPost(e){
  try{
    const cfg=config_();
    if(typeof testWindowAllowed_==="function"&&!testWindowAllowed_(cfg))return json_({ok:false,code:"DISABLED"});
    return json_(handle_(e&&e.postData?e.postData.contents:null,cfg,{now:()=>Date.now(),owner:()=>Session.getEffectiveUser().getEmail(),sign:signGas_,open:storeGas_,lock:lockGas_,mail:mailGas_}))}
  catch(_){return json_({ok:false,code:"BACKEND_ERROR"})}
}


// Run manually in the Apps Script editor after private single-file authorization.
// No writes or mail. If per-file access fails, stop; do not widen OAuth scopes.
function verifyRuntime_(){
  const cfg=config_();
  if(!["test","production"].includes(cfg.mode))fail_("DISABLED");
  if(!cfg.owner||Session.getEffectiveUser().getEmail()!==cfg.owner)fail_("WRONG_ACCOUNT");
  if(!cfg.sheetId||!cfg.secret||cfg.secret.length<32)fail_("CONFIG_INVALID");
  if(signGas_("The quick brown fox jumps over the lazy dog","key")!=="f7bc83f430538424b13298e6aa6fb143ef4d59a14946175997479dbc2d1a3cd8")fail_("HMAC_SELF_TEST_FAILED");
  const rows=storeGas_(cfg).list();
  inspectRows_(rows,"",dateKey_(Date.now()));
  return {ok:true,headerColumns:CNX_HEADERS.length,mode:cfg.mode,writePerformed:false,mailSent:false};
}
