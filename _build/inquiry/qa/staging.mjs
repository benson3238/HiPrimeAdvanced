// Private, short-lived integration harness. Never mount on a production domain.
import {fetchRelay_,signRelay_,limitedText_,verifyHttp_,backendHttp_} from "../worker/worker.mjs";
const TEST_HOST="__EXACT_TEST_HOST__";
const PUBLIC_SITEKEY="__PUBLIC_WIDGET_KEY__";
const headers={"Cache-Control":"no-store","Referrer-Policy":"same-origin","X-Frame-Options":"DENY",
  "X-Content-Type-Options":"nosniff","X-Robots-Tag":"noindex, nofollow",
  "Content-Security-Policy":"default-src 'none'; script-src 'self' https://challenges.cloudflare.com; frame-src https://challenges.cloudflare.com; style-src 'unsafe-inline'; connect-src 'self' https://challenges.cloudflare.com; form-action 'self'; base-uri 'none'; frame-ancestors 'none'"};
function response(body,status=200,more={}){
  return new Response(body,{status,headers:{...headers,...more}});
}
const denied=()=>response("Unavailable",404);
function sameAccess(a,b){
  if(!a||a.length!==64||b.length!==64)return false;
  let diff=0;for(let i=0;i<64;i++)diff|=a.charCodeAt(i)^b.charCodeAt(i);
  return diff===0;
}
// An extra per-isolate ceiling for dashboard QA only. Production still requires
// three actual Cloudflare rate limit bindings. Only three fixed rows can exist.
function isolateLimit(n) {
  let end=0;
  const counts=new Map();
  return {async limit({key}){
    const now=Date.now();
    if(now>=end){end=now+60000;counts.clear()}
    if(!counts.has(key)&&counts.size>=32)return {success:false};
    const count=(counts.get(key)||0)+1;counts.set(key,count);
    return {success:count<=n};
  }};
}
const qaLimiters={CNX_IP_LIMITER:isolateLimit(8),CNX_RECIPIENT_LIMITER:isolateLimit(3),CNX_TOTAL_LIMITER:isolateLimit(30)};
const languages=["zh-TW","en","ja"];
function fixture(lang) {
  const idx=languages.indexOf(lang);
  return {requestId:"bb09db53-fc59-478c-8fd2-7778bb1220a"+idx,lang,company:"CHONEX QA",
    name:"QA",email:"edge"+idx+"@example.invalid",country:"TW",product:"generator",purposes:["quote"],
    message:"CHONEX B09 integration test",when:"",qty:"",phone:""};
}
function webPage(content){
  return response('<!doctype html><html lang="zh-TW"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CHONEX B09 · 隔離驗收</title><style>body{background:#102320;color:#e9f1ec;font:16px/1.7 system-ui;margin:8vh auto;max-width:39rem;padding:0 22px}h1{font-size:1.5rem}small{color:#97e3b9;letter-spacing:2px}input,button{font:inherit;padding:10px 14px;border-radius:8px;border:0;margin:6px 6px 6px 0}input{max-width:82%}button{background:#8fe3ad;color:#102320;cursor:pointer}button:disabled{opacity:.5}p{overflow-wrap:anywhere}</style><main><small>CHONEX　/　B09</small><h1>詢價系統隔離驗收</h1><p>限定虛構資料。只寫入測試試算表，不寄信。</p>'+content+'</main></html>',200,{"Content-Type":"text/html; charset=utf-8"});
}
// Served to browsers as an external script. This code runs in the DOM only.
const CLIENT=String.raw`(function browserTest(){
  const status=document.querySelector("[role=status]");
  const key=document.querySelector("main [data-key]").dataset.key;
  function verify(row){
    return new Promise((resolve,reject)=>{
      if(!window.turnstile)return reject(Error("Turnstile 尚未載入"));
      const holder=document.createElement("div");document.querySelector("#widget").append(holder);
      let widget;
      const timer=setTimeout(()=>finish(null),240000);
      function finish(token){
        clearTimeout(timer);
        if(widget)try{window.turnstile.remove(widget)}catch(_){}
        holder.remove();
        if(token)resolve(token);else reject(Error("驗證未通過"));
      }
      widget=window.turnstile.render(holder,{sitekey:key,action:"cnx_inquiry",cData:row.requestId,
        language:row.lang==="zh-TW"?"zh-tw":row.lang,size:holder.clientWidth<300?"compact":"flexible",
        retry:"never","response-field":false,callback:finish,"error-callback":()=>{finish(null);return true},
        "expired-callback":()=>finish(null),"timeout-callback":()=>finish(null)});
    });
  }
  async function send(lang){
    const row=fixtures.find(row=>row.lang===lang);
    const turnstileToken=await verify(row);
    const r=await fetch("/api/inquiry",{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({...row,turnstileToken}),referrerPolicy:"origin",credentials:"same-origin",redirect:"error",cache:"no-store"});
    if(!r.headers.get("content-type")?.includes("application/json"))return lang+" HTTP "+r.status;
    const result=await r.json();
    if(r.ok&&result.ok===true&&/^CNX-RFQ-\d{8}-\d{4}$/.test(result.inquiryId)&&typeof result.duplicate==="boolean")
      return lang+" "+result.inquiryId+(result.duplicate?" 已有同一筆":" 已寫入");
    return lang+" "+r.status+" "+String(result.code||"RECEIPT_UNKNOWN");
  }
  const buttons=Array.from(document.querySelectorAll("button"));
  for(const b of buttons)b.addEventListener("click",async()=>{
    buttons.forEach(x=>x.disabled=true);status.textContent="正在進行驗證與回讀…";
    try{
      if(b.hasAttribute("data-check")){
        const r=await fetch("/diagnostics",{method:"POST",credentials:"same-origin",cache:"no-store",redirect:"error",referrerPolicy:"origin"});
        const info=await r.json();
        status.textContent="原轉址模式 "+info.mode+" ｜ Turnstile "+info.turnstile+" ｜ Google "+info.script;
        return;
      }
      const langs=b.dataset.lang.split(",");
      const out=langs.map(lang=>lang+" 等待驗證");
      await Promise.all(langs.map(async(lang,index)=>{
        try{out[index]=await send(lang)}catch(_){out[index]=lang+" 未確認收件"}
        status.textContent=out.join(" ｜ ");
      }));
    }catch(_){status.textContent="未確認收件，請以相同語系重試。"}
    finally{buttons.forEach(x=>x.disabled=false)}
  });
})();`;
// Operator-only negative controls. No valid Turnstile tokens, inquiry
// content, IDs, keys or addresses are returned by these probes.
async function diagnostics(env){
  const result={mode:"supported",turnstile:"no-response",script:"no-response"};
  try{ new Request("https://example.invalid/",{redirect:"error"}) }
  catch(_){result.mode="unsupported"}
  try{
    const r=await verifyHttp_(fetch,{secret:env.TURNSTILE_SECRET_KEY,response:"invalid-qa-probe"});
    const code=r?.["error-codes"]?.[0];
    result.turnstile=r?.success===false&&["invalid-input-response","invalid-input-secret","missing-input-secret","internal-error","bad-request"].includes(code)?code:"unexpected";
  }catch(e){result.turnstile=e.message==="UPSTREAM_INVALID"?"http-or-json-error":"transport-error"}
  try{
    if(!/^https:\/\/script\.google\.com\/macros\/s\/[A-Za-z0-9_-]+\/exec$/.test(env.CNX_APP_SCRIPT_URL))return result;
    const ts=Date.now(),body="{}";
    const sig=await signRelay_(String(ts)+"\n"+body,env.CNX_RELAY_SECRET);
    const r=await backendHttp_(fetch,env.CNX_APP_SCRIPT_URL,JSON.stringify({v:1,ts,body,sig}));
    result.script=r?.ok===false&&["INVALID_INPUT","UNAUTHORIZED","DISABLED","WRONG_ACCOUNT","CONFIG_INVALID"].includes(r.code)?r.code:"unexpected";
  }catch(e){result.script=["UPSTREAM_INVALID","UPSTREAM_REDIRECT_DENIED"].includes(e.message)?e.message:"transport-error"}
  return result;
}
const checkLimit=isolateLimit(3);
async function runStaging(request,env,host=TEST_HOST,key=PUBLIC_SITEKEY){
  const u=new URL(request.url),secret=env.CNX_RELAY_SECRET;
  const expiry=Number(secret?.split(".")[0]),now=Date.now();
  if(!/^[a-z0-9-]+\.[a-z0-9-]+\.workers\.dev$/.test(host)||u.protocol!=="https:"||
     u.host!==host||u.search||!Number.isSafeInteger(expiry)||expiry<=now||expiry>now+3600000||
     secret.length<75||!/^0x[A-Za-z0-9_-]{16,62}$/.test(key)||!env.TURNSTILE_SECRET_KEY||
     /^[123]x0{8,}/.test(env.TURNSTILE_SECRET_KEY)||!env.CNX_APP_SCRIPT_URL)return denied();
  if(request.method==="POST"&&request.headers.get("Origin")!==u.origin)return denied();
  const access=await signRelay_("CHONEX QA access v1",secret);
  const session=await signRelay_("CHONEX QA browser v1",secret);
  const cookie=request.headers.get("Cookie")?.match(/(?:^|; *)__Host-b09=([a-f0-9]{64})(?:;|$)/)?.[1];
  if(request.method==="POST"&&u.pathname==="/session"){
    let value;
    try{value=new URLSearchParams(await limitedText_(request,256)).get("access")}catch(_){return denied()}
    if(!sameAccess(value,access))return denied();
    return response(null,303,{Location:"/","Set-Cookie":"__Host-b09="+session+"; Max-Age=1800; Path=/; Secure; HttpOnly; SameSite=Strict"});
  }
  if(!sameAccess(cookie,session)){
    if(request.method==="GET"&&u.pathname==="/")return webPage('<form method="post" action="/session" autocomplete="off"><label>限時驗收碼<br><input name="access" type="password" maxlength="64" autocomplete="off" required></label><button>進入驗收</button></form>');
    return denied();
  }
  if(request.method==="POST"&&u.pathname==="/diagnostics"){
    if(!(await checkLimit.limit({key:"check"})).success)return denied();
    return response(JSON.stringify(await diagnostics(env)),200,{"Content-Type":"application/json; charset=utf-8"});
  }
  if(request.method==="GET"&&u.pathname==="/")return webPage('<div id="widget" data-key="'+key+'"></div><button data-lang="zh-TW">繁中驗收</button><button data-lang="en,ja">英文與日文並行驗收</button><button data-lang="zh-TW,zh-TW,en,ja">三語及重送驗收</button><button data-check>連線檢查</button><p role="status">請選擇語系。重試會沿用原識別碼。</p><script src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit" defer></script><script src="/qa.js" defer></script>');
  if(request.method==="GET"&&u.pathname==="/qa.js"){
    return response("const fixtures="+JSON.stringify(languages.map(fixture))+";\n"+CLIENT,200,{"Content-Type":"application/javascript; charset=utf-8"});
  }
  if(request.method!=="POST"||u.pathname!=="/api/inquiry")return denied();
  let body;
  try{body=JSON.parse(await limitedText_(request,8192))}catch(_){return denied()}
  if(!body||!languages.includes(body.lang)||typeof body.turnstileToken!=="string")return denied();
  const fixed=fixture(body.lang);
  if(Object.keys(body).length!==Object.keys(fixed).length+1||Object.keys(fixed).some(k=>JSON.stringify(body[k])!==JSON.stringify(fixed[k])))return denied();
  const cfg={CNX_RELAY_MODE:"test",CNX_ORIGIN:u.origin,CNX_RELAY_SECRET:secret,
    CNX_APP_SCRIPT_URL:env.CNX_APP_SCRIPT_URL,TURNSTILE_SECRET_KEY:env.TURNSTILE_SECRET_KEY};
  for(const k of Object.keys(qaLimiters))cfg[k]=env[k]||qaLimiters[k];
  const h=new Headers(request.headers);h.delete("Cookie");h.delete("Content-Length");
  return fetchRelay_(new Request(u.href,{method:"POST",headers:h,body:JSON.stringify(body)}),cfg);
}
export {runStaging,fixture};
export default {fetch(request,env){return runStaging(request,env)}};
