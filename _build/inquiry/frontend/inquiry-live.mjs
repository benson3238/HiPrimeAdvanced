import {productionAllowed_} from "./inquiry-core.mjs";
import {mount_} from "./inquiry-ui.mjs";

const words={
  "zh-TW":{
    lead:"填妥資料後，可直接送出詢價，或選擇使用郵件程式寄送。",title:"線上詢價",
    intro:"按下送出後會進行安全驗證。畫面顯示詢價編號後，表示我們已收到資料。",
    submit:"送出詢價", retry:"以原資料重試", verifying:"正在進行安全驗證…", submitting:"正在確認收件…",
    received:"已收到您的詢價。請保留詢價編號 ",unknown:"尚無法確認是否收件。請保留本頁，稍後以原資料重試。請求識別碼 ",
    conflict:"資料與先前送出的內容不同，已停止送出。請聯繫我們並提供識別碼 ",
    invalid:"請檢查必填欄位、聯絡目的及 Email。",verification:"安全驗證未通過，請重試或改用電子郵件。",
    rate:"詢價次數過多，請稍後重試。",unavailable:"暫時無法線上送出，請改用電子郵件。",done:"已收件",
    consent:"送出前，請閱讀我們的",email:"改用郵件程式"
  },
  en:{
    lead:"Submit your inquiry online or send it from your email app.",title:"Online inquiry",
    intro:"A security check runs when you submit. Keep the reference number that confirms receipt.",
    submit:"Submit inquiry",retry:"Retry this inquiry",verifying:"Verifying…",submitting:"Confirming receipt…",
    received:"Inquiry received. Your reference number is ",unknown:"Receipt is unconfirmed. Keep this page open and retry the same inquiry. Request ID ",
    conflict:"The details differ from the original submission. Please contact us with this request ID ",
    invalid:"Check the required fields, purpose and email address.",verification:"Verification failed. Try again or send an email.",
    rate:"Too many requests. Please try again later.",unavailable:"Online submission is unavailable. Please email us.",done:"Received",
    consent:"Before submitting, please read our ",email:"Use email instead"
  },
  ja:{
    lead:"フォームから直接送信するか、メールソフトからお問い合わせください。",title:"オンラインでのお問い合わせ",
    intro:"送信時にセキュリティ確認を行います。受付番号が表示されたら、番号をお控えください。",
    submit:"問い合わせを送信",retry:"同じ内容で再試行",verifying:"セキュリティ確認中…",submitting:"受付を確認しています…",
    received:"お問い合わせを受け付けました。受付番号 ",unknown:"受付を確認できません。このページを閉じずに同じ内容で再試行してください。リクエストID ",
    conflict:"送信内容が前回と異なります。次のリクエストIDを添えてご連絡ください。 ",
    invalid:"必須項目、お問い合わせの目的、メールアドレスをご確認ください。",verification:"認証できませんでした。再試行するか、メールをご利用ください。",
    rate:"しばらくしてから再度お試しください。",unavailable:"現在オンラインで送信できません。メールをご利用ください。",done:"受付済み",
    consent:"送信前にご確認ください。",email:"メールソフトを使う"
  }
};

async function start(){
  const origin=location.origin,lang=document.documentElement.lang;
  const form=document.getElementById("inquiry"),copy=words[lang];
  const expected={"zh-TW":"/contact/",en:"/en/contact/",ja:"/jp/contact/"};
  if(!form||!copy||location.pathname!==expected[lang]||origin!=="https://cnxpwr.com"||
    !window.isSecureContext||!window.crypto?.randomUUID||document.getElementById("cnx-online-preview"))return;
  const mail=form.querySelector('button[type="submit"]'),lead=document.querySelector(".phero .lead");
  const notes=form.querySelectorAll("p.small"),privacy=notes[1]?.querySelector("a");
  if(!lead||!mail||!privacy||notes.length!==2)return;
  const abort=new AbortController(),timer=setTimeout(()=>abort.abort(),4000);
  let cfg;
  try{
    const response=await fetch("/api/inquiry/config",{credentials:"omit",cache:"no-store",redirect:"error",referrerPolicy:"no-referrer",signal:abort.signal});
    if(response.status!==200||!/^application\/json\b/i.test(response.headers.get("content-type")||""))return;
    const v=await response.json();
    if(v?.enabled!==true||Object.keys(v).length!==2)return;
    cfg={mode:"production",lang,origin,siteKey:v.siteKey};
    if(!productionAllowed_(cfg,origin))return;
  }catch(_){return}finally{clearTimeout(timer)}
  const panel=document.createElement("section");
  panel.id="cnx-online";
  panel.hidden=true;
  panel.setAttribute("aria-labelledby","cnx-online-title");
  panel.innerHTML='<h2 id="cnx-online-title"></h2><p class="cnx-intro"></p><div class="cnx-widget"></div><button class="btn btn-primary" type="button" disabled></button><p role="status" aria-live="polite" tabindex="-1"></p>';
  notes[1].replaceChildren(copy.consent,privacy);
  notes[0].before(notes[1],panel);
  notes[0].before(mail);
  mount_(panel,form,cfg,copy);
  if(panel.hidden)return;
  lead.textContent=copy.lead;
  mail.classList.replace("btn-primary","btn-ghost");
  mail.textContent=copy.email;
}
start().catch(()=>{});
