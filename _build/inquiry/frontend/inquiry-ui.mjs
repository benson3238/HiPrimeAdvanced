import {createInquiryClient_} from "./inquiry-core.mjs";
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
          language:config.lang==="zh-TW"?"zh-tw":config.lang,execution:"render",appearance:"always",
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
      credentials:"omit",cache:"no-store",redirect:"error",referrerPolicy:"origin",signal:abort.signal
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
function mount_(panel,form,config,copy){
  if(!panel||!form||!window.isSecureContext||!window.crypto||typeof crypto.randomUUID!=="function")return;
  const title=panel.querySelector("h2"),intro=panel.querySelector(".cnx-intro"),button=panel.querySelector("button"),status=panel.querySelector("[role=status]"),widget=panel.querySelector(".cnx-widget");
  if(!title||!intro||!button||!status||!widget)return;
  const challenge=makeChallenge_(widget,config);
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
  form.addEventListener("submit",e=>{if(locked){e.preventDefault();e.stopImmediatePropagation();return}
    if(config.mode==="production"&&e.submitter!==form.querySelector('button[type="submit"]')){
      e.preventDefault();e.stopImmediatePropagation();void client.submit();
    }},true);
  if(config.mode==="production"){
    form.addEventListener("keydown",e=>{
      if(e.key==="Enter"&&!e.isComposing&&e.target.matches("input:not([type=checkbox])")){
        e.preventDefault();if(!locked)void client.submit();
      }
    });
  }
  button.addEventListener("click",()=>{void client.submit()});
}

export {mount_,loadTurnstile_,makeChallenge_,postInquiry_,collectInquiry_};
