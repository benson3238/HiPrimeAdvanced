/* CHONEX B09: opt-in isolated preview only. Existing mailto stays intact. */
import {previewAllowed_} from "./inquiry-core.mjs";

const COPY={
 "zh-TW":{title:"線上詢價測試",intro:"僅使用虛構資料與 .invalid 測試信箱，不寄出真實郵件。",submit:"送出測試詢價",retry:"以相同資料重試",verifying:"正在進行安全驗證…",submitting:"正在確認測試收件…",received:"測試收件已確認，編號：",unknown:"目前無法確認是否已收件。請保留本頁及原資料，手動重試；不要另建相同詢價。請求識別碼：",conflict:"請求識別碼與既有資料不符，已停止送出。請保留識別碼並通知管理人：",invalid:"請確認必填欄位、產品及聯絡目的。",testOnly:"此為隔離測試，Email 必須以 .invalid 結尾。",verification:"安全驗證未通過，請手動重試。",rate:"請求過於頻繁，請稍後手動重試。",unavailable:"目前無法使用線上測試。請勿輸入或寄送真實客戶資料。",done:"完成"},
 en:{title:"Online inquiry test",intro:"Use fictional data and an .invalid test address only. Do not send real email.",submit:"Submit test inquiry",retry:"Retry the same inquiry",verifying:"Verifying security…",submitting:"Checking test receipt…",received:"Test receipt confirmed. Reference: ",unknown:"Receipt is not yet confirmed. Keep this page and the original data; retry manually. Do not create another inquiry for the same request. Request ID: ",conflict:"Request ID conflicts with an existing record. Submission stopped. Retain this ID for the administrator: ",invalid:"Check the required fields, product and contact purpose.",testOnly:"This is an isolated test. Your email address must end in .invalid.",verification:"Security verification failed. Please retry manually.",rate:"Too many requests. Please retry manually later.",unavailable:"Online testing is unavailable. Do not enter or send real customer data.",done:"Completed"},
 ja:{title:"オンラインお問い合わせのテスト",intro:"架空のデータと .invalid のテスト用アドレスのみをご使用ください。実際のメールは送信しないでください。",submit:"テスト問い合わせを送信",retry:"同じ内容で再試行",verifying:"セキュリティ確認中…",submitting:"テスト受付確認中…",received:"テスト受付を確認しました。受付番号：",unknown:"受付を確認できません。このページと元の内容を保持し、手動で再試行してください。同じ問い合わせを新規作成しないでください。リクエストID：",conflict:"リクエストIDが既存の記録と一致しないため、送信を停止しました。管理者へ次のIDをお知らせください：",invalid:"必須項目、製品およびお問い合わせ目的をご確認ください。",testOnly:"隔離テストのため、メールアドレスは .invalid で終わるものをご使用ください。",verification:"セキュリティ確認に失敗しました。手動で再試行してください。",rate:"リクエストが多すぎます。時間をおいて手動で再試行してください。",unavailable:"オンラインテストをご利用いただけません。実際のお客様情報の入力や送信は行わないでください。",done:"完了"}
};
import {mount_} from "./inquiry-ui.mjs";
function mountInquiryPreview_(){
  const panel=document.getElementById("cnx-online-preview"),form=document.getElementById("inquiry");
  if(!panel||!form)return;
  let config;
  try{config=JSON.parse(panel.dataset.cnxConfig)}catch(_){return}
  // Preview cannot be enabled on the two production origins or without a secure context.
  if(!previewAllowed_(config,location.origin)||!window.isSecureContext||!window.crypto||typeof crypto.randomUUID!=="function")return;
  mount_(panel,form,config,COPY[config.lang]);
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",mountInquiryPreview_,{once:true});
else mountInquiryPreview_();
