/* CHONEX B09: opt-in isolated preview only. Existing mailto stays intact. */
import {previewAllowed_,createInquiryClient_} from "./inquiry-core.mjs";

const COPY={
 "zh-TW":{title:"線上詢價測試",intro:"僅使用虛構資料與 .invalid 測試信箱，不寄出真實郵件。",submit:"送出測試詢價",retry:"以相同資料重試",verifying:"正在進行安全驗證…",submitting:"正在確認測試收件…",received:"測試收件已確認，編號：",unknown:"目前無法確認是否已收件。請保留本頁及原資料，手動重試；不要另建相同詢價。請求識別碼：",conflict:"請求識別碼與既有資料不符，已停止送出。請保留識別碼並通知管理人：",invalid:"請確認必填欄位、產品及聯絡目的。",testOnly:"此為隔離測試，Email 必須以 .invalid 結尾。",verification:"安全驗證未通過，請手動重試。",rate:"請求過於頻繁，請稍後手動重試。",unavailable:"目前無法使用線上測試。請勿輸入或寄送真實客戶資料。",done:"完成"},
 en:{title:"Online inquiry test",intro:"Use fictional data and an .invalid test address only. Do not send real email.",submit:"Submit test inquiry",retry:"Retry the same inquiry",verifying:"Verifying security…",submitting:"Checking test receipt…",received:"Test receipt confirmed. Reference: ",unknown:"Receipt is not yet confirmed. Keep this page and the original data; retry manually. Do not create another inquiry for the same request. Request ID: ",conflict:"Request ID conflicts with an existing record. Submission stopped. Retain this ID for the administrator: ",invalid:"Check the required fields, product and contact purpose.",testOnly:"This is an isolated test. Your email address must end in .invalid.",verification:"Security verification failed. Please retry manually.",rate:"Too many requests. Please retry manually later.",unavailable:"Online testing is unavailable. Do not enter or send real customer data.",done:"Completed"},
 ja:{title:"オンラインお問い合わせのテスト",intro:"架空のデータと .invalid のテスト用アドレスのみをご使用ください。実際のメールは送信しないでください。",submit:"テスト問い合わせを送信",retry:"同じ内容で再試行",verifying:"セキュリティ確認中…",submitting:"テスト受付確認中…",received:"テスト受付を確認しました。受付番号：",unknown:"受付を確認できません。このページと元の内容を保持し、手動で再試行してください。同じ問い合わせを新規作成しないでください。リクエストID：",conflict:"リクエストIDが既存の記録と一致しないため、送信を停止しました。管理者へ次のIDをお知らせください：",invalid:"必須項目、製品およびお問い合わせ目的をご確認ください。",testOnly:"隔離テストのため、メールアドレスは .invalid で終わるものをご使用ください。",verification:"セキュリティ確認に失敗しました。手動で再試行してください。",rate:"リクエストが多すぎます。時間をおいて手動で再試行してください。",unavailable:"オンラインテストをご利用いただけません。実際のお客様情報の入力や送信は行わないでください。",done:"完了"}
};
let scriptPromise=null;
function loadTurnstile_(){
  if(scriptPromise)return scriptPromise;
  const promise=new Promise((resolve,reject)=>{
    let script=null,settled=false;
    const finish=(err)=>{
      if(settled)return;settled=true;clearTimeout(timer);
      if(err){if(script)script.remove();reject(err)}
      else resolve(window.turnstile);
    };
    const timer=setTimeout(()=>finish(Error("load timeout")),15000);
    const ready=()=>{
      try{
        if(!window.turnstile||typeof window.turnstile.render!=="function")throw Error("missing Turnstile");
        if(typeof window.turnstile.ready==="function")window.turnstile.ready(()=>finish());
        else finish();
      }catch(e){finish(e)}
    };
    if(window.turnstile){ready();return}
    script=document.createElement("script");
    script.src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
    script.async=true;script.referrerPolicy="no-referrer";
    script.onload=ready;script.onerror=()=>finish(Error("load error"));
    document.head.appendChild(script);
  });
  scriptPromise=promise.catch(e=>{scriptPromise=null;throw e});
  return scriptPromise;
}
function makeChallenge_(container,config){
  let api=null,widget=null;
  function cleanup(){
    if(api&&widget!==null)try{api.remove(widget)}catch(_){}
    widget=null;container.replaceChildren();
  }
  async function challenge(id){
    cleanup();api=await loadTurnstile_();
    return new Promise((resolve,reject)=>{
      let settled=false;
      const finish=(err,token)=>{
        if(settled)return;settled=true;clearTimeout(timer);
        if(err)reject(err);else resolve(token);
      };
      const timer=setTimeout(()=>finish(Error("challenge timeout")),180000);
      try{
        widget=api.render(container,{
          sitekey:config.siteKey,action:"cnx_inquiry",cData:id,
          theme:"dark",size:container.getBoundingClientRect().width<300?"compact":"flexible",
          language:config.lang,execution:"render",appearance:"always",
          retry:"never","refresh-expired":"never","refresh-timeout":"never","response-field":false,
          callback:token=>finish(null,token),
          "error-callback":()=>{finish(Error("challenge error"));return true},
          "expired-callback":()=>finish(Error("challenge expired")),
          "timeout-callback":()=>finish(Error("challenge timeout")),
          "unsupported-callback":()=>finish(Error("unsupported"))
        });
        if(widget===undefined||widget===null)finish(Error("widget missing"));
      }catch(e){finish(e)}
    });
  }
  return {challenge,cleanup};
}
async function postInquiry_(payload){
  const abort=new AbortController(),timer=setTimeout(()=>abort.abort(),45000);
  try{
    const res=await fetch("/api/inquiry",{
      method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload),
      credentials:"omit",cache:"no-store",redirect:"error",referrerPolicy:"no-referrer",signal:abort.signal
    });
    if(!/^application\/json(?:\s*;.*)?$/i.test(res.headers.get("content-type")||""))throw Error("bad response");
    const raw=await res.text();if(raw.length>8192)throw Error("bad response length");
    return {status:res.status,body:JSON.parse(raw)};
  }finally{clearTimeout(timer)}
}
function collectInquiry_(form,config){
  const field=k=>form.elements.namedItem(k);
  for(const k of ["company","country","name","email"]){const el=field(k);el.value=el.value.trim()}
  if(!form.reportValidity())return null;
  const boxes=Array.from(form.querySelectorAll('input[name="purpose"]')),checked=boxes.filter(x=>x.checked);
  const err=document.getElementById("purpose-err");
  if(!checked.length){
    if(err)err.hidden=false;
    if(boxes[0]){boxes[0].setAttribute("aria-invalid","true");boxes[0].focus()}
    return null;
  }
  if(err)err.hidden=true;
  const out={lang:config.lang,purposes:checked.map(x=>x.value)};
  for(const k of ["company","country","name","email","product","message","when","qty","phone"])out[k]=field(k).value;
  return out;
}
function mountInquiryPreview_(){
  const panel=document.getElementById("cnx-online-preview"),form=document.getElementById("inquiry");
  if(!panel||!form)return;
  let config;
  try{config=JSON.parse(panel.dataset.cnxConfig)}catch(_){return}
  // Preview cannot be enabled on the two production origins or without a secure context.
  if(!previewAllowed_(config,location.origin)||!window.isSecureContext||!window.crypto||typeof crypto.randomUUID!=="function")return;
  const title=panel.querySelector("h2"),intro=panel.querySelector(".cnx-intro"),button=panel.querySelector("button"),status=panel.querySelector("[role=status]"),widget=panel.querySelector(".cnx-widget");
  if(!title||!intro||!button||!status||!widget)return;
  const copy=COPY[config.lang],challenge=makeChallenge_(widget,config);
  const max={company:160,country:100,name:100,email:254,message:2500,when:120,qty:120,phone:80};
  for(const [key,limit] of Object.entries(max)){const el=form.elements.namedItem(key);if(el)el.maxLength=limit}
  title.textContent=copy.title;intro.textContent=copy.intro;panel.hidden=false;
  const controls=Array.from(form.querySelectorAll('input,select,textarea,button[type="submit"]')).filter(el=>!panel.contains(el));
  const saved=new Map();
  let locked=false;
  function lockFields(next){
    if(next===locked)return;
    locked=next;
    if(next){for(const el of controls){saved.set(el,el.disabled);el.disabled=true}}
    else{for(const el of controls){el.disabled=saved.get(el)===true}saved.clear()}
  }
  function render(s){
    lockFields(s.locked);
    panel.dataset.phase=s.phase;
    panel.setAttribute("aria-busy",String(s.phase==="verifying"||s.phase==="submitting"));
    button.disabled=!s.canSubmit;
    button.textContent=s.phase==="received"?copy.done:s.phase==="uncertain"?copy.retry:copy.submit;
    const errors={INVALID_INPUT:copy.invalid,INVALID_REQUEST:copy.invalid,TEST_ONLY:copy.testOnly,VERIFICATION_FAILED:copy.verification,VERIFICATION_UNAVAILABLE:copy.verification,RATE_LIMITED:copy.rate,PAYLOAD_TOO_LARGE:copy.invalid,INVALID_CONTENT_TYPE:copy.invalid,ORIGIN_DENIED:copy.unavailable};
    const phases={verifying:copy.verifying,submitting:copy.submitting,received:copy.received+s.receiptId,uncertain:copy.unknown+s.requestId,conflict:copy.conflict+s.requestId,disabled:copy.unavailable};
    status.textContent=phases[s.phase]||(s.code?(errors[s.code]||copy.unavailable):"");
    if(["received","uncertain","conflict"].includes(s.phase))status.focus();
  }
  const client=createInquiryClient_(config,location.origin,{collect:()=>collectInquiry_(form,config),uuid:()=>crypto.randomUUID().toLowerCase(),challenge:challenge.challenge,post:postInquiry_,render,cleanup:challenge.cleanup});
  // Do not open a second mail draft for an already submitted/uncertain request.
  form.addEventListener("submit",e=>{if(locked){e.preventDefault();e.stopImmediatePropagation()}},true);
  button.addEventListener("click",()=>{void client.submit()});
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",mountInquiryPreview_,{once:true});
else mountInquiryPreview_();
export {loadTurnstile_,makeChallenge_,postInquiry_,collectInquiry_,mountInquiryPreview_};
