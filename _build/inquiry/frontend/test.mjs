// Offline core tests. No browser, network, real data, or mail.
import {previewAllowed_,preparePreview_,classifyReceipt_,createInquiryClient_} from "./inquiry-core.mjs";
async function frontendTests_(){
  const out=[];const ck=(x,label)=>{if(!x)throw Error("FAIL "+label);out.push(label)};
  const origin="https://qa.example.invalid",id1="123e4567-e89b-42d3-a456-426614174000",id2="123e4567-e89b-42d3-a456-426614174001";
  const cfg={mode:"test",origin,siteKey:"mock-sitekey",lang:"zh-TW"};
  const base={lang:"zh-TW",company:" 測試公司 ",country:"TW",name:"Test",email:"qa@example.invalid",product:"generator",purposes:["other","quote"],message:"=1+1",phone:"+8860"};
  const receipt={status:200,body:{ok:true,inquiryId:"CNX-RFQ-20261214-0001",duplicate:false}};
  function harness(c=cfg,a=origin){
    let h={raw:{...base},calls:[],states:[],id:0,res:receipt,challengeError:false,postError:false,hold:null,tokenCount:0};
    const io={collect:()=>{h.calls.push("collect");return h.raw},uuid:()=>[id1,id2][Math.min(h.id++,1)],challenge:async id=>{h.calls.push(["challenge",id]);if(h.hold)await h.hold;if(h.challengeError)throw Error("challenge");return "token-"+(++h.tokenCount)},post:async body=>{h.calls.push(["post",JSON.parse(JSON.stringify(body))]);if(h.postError)throw Error("network");return h.res},render:s=>h.states.push({...s}),cleanup:()=>h.calls.push("cleanup")};
    h.client=createInquiryClient_(c,a,io);h.posts=()=>h.calls.filter(x=>Array.isArray(x)&&x[0]==="post").map(x=>x[1]);return h;
  }
  let h=harness({...cfg,mode:"disabled"});ck(h.client.getState().phase==="disabled"&&!(await h.client.submit())&&!h.calls.length,"01 disabled no work");
  h=harness(cfg,"https://wrong.invalid");ck(h.client.getState().phase==="disabled"&&!(await h.client.submit())&&!h.calls.length,"02 exact origin");
  h=harness({...cfg,origin:"https://cnxpwr.com"},"https://cnxpwr.com");ck(h.client.getState().phase==="disabled","03 production origin denied");
  h=harness({...cfg,siteKey:""});ck(h.client.getState().phase==="disabled","04 missing key disabled");
  h=harness();h.raw={...base,company:" "};ck(!(await h.client.submit())&&!h.posts().length&&h.client.getState().code==="INVALID_INPUT","05 required validation");
  h=harness();h.raw={...base,email:"someone@example.com"};ck(!(await h.client.submit())&&h.client.getState().code==="TEST_ONLY"&&!h.posts().length,"06 test-only address");
  h=harness();h.raw={...base,purposes:[]};ck(!(await h.client.submit())&&!h.posts().length,"07 purpose required");
  h=harness();h.raw={...base,product:"bad"};ck(!(await h.client.submit())&&!h.posts().length,"08 product allowlist");
  h=harness();h.raw={...base,sheetId:"untrusted"};ck(!(await h.client.submit())&&!h.posts().length,"09 no unknown fields");
  h=harness();h.challengeError=true;ck(!(await h.client.submit())&&h.client.getState().phase==="ready"&&!h.posts().length,"10 challenge failure no post");
  h=harness();let release;h.hold=new Promise(r=>release=r);const inflight=h.client.submit();ck(h.client.getState().phase==="verifying"&&h.client.getState().locked,"11 lock on challenge");ck(!(await h.client.submit()),"12 double click ignored");release();ck(await inflight&&h.posts().length===1,"13 one submission");
  ck(h.posts()[0].requestId===id1&&h.posts()[0].company==="測試公司"&&h.posts()[0].purposes.join("|")==="quote|other"&&h.posts()[0].message==="=1+1","14 normalized exact payload");
  ck(h.calls.find(x=>Array.isArray(x)&&x[0]==="challenge")[1]===h.posts()[0].requestId,"15 token bound to request");
  ck(h.client.getState().phase==="received"&&h.client.getState().receiptId===receipt.body.inquiryId&&!h.client.getState().canSubmit&&!(await h.client.submit())&&h.posts().length===1,"16 confirmed receipt cannot resubmit");
  h=harness();h.res={status:200,body:{ok:true}};ck(!(await h.client.submit())&&h.client.getState().phase==="uncertain"&&h.client.getState().requestId===id1,"17 malformed success unknown");
  h.raw={...base,company:"CHANGED"};h.res={status:200,body:{...receipt.body,duplicate:true}};ck(await h.client.submit()&&h.posts()[1].requestId===h.posts()[0].requestId&&h.posts()[1].company===h.posts()[0].company&&h.posts()[1].turnstileToken!==h.posts()[0].turnstileToken,"18 retry same immutable data with fresh token");
  h=harness();h.postError=true;ck(!(await h.client.submit())&&h.client.getState().phase==="uncertain"&&h.client.getState().locked,"19 timeout unknown");
  h.postError=false;h.challengeError=true;ck(!(await h.client.submit())&&h.client.getState().phase==="uncertain"&&h.posts().length===1,"20 prior uncertainty survives challenge rejection");
  h.challengeError=false;h.res={status:429,body:{ok:false,code:"RATE_LIMITED"}};ck(!(await h.client.submit())&&h.client.getState().phase==="uncertain","21 prior uncertainty survives rate rejection");
  h.res=receipt;ck(await h.client.submit()&&h.posts().every(x=>x.requestId===id1),"22 recovery same request");
  h=harness();h.res={status:400,body:{ok:false,code:"INVALID_INPUT"}};ck(!(await h.client.submit())&&h.client.getState().phase==="ready"&&!h.client.getState().locked,"23 known rejection unlocks");
  h.raw={...base,name:"Edited"};h.res=receipt;ck(await h.client.submit()&&h.posts()[1].requestId===id2&&h.posts()[1].name==="Edited","24 edited rejected request gets new ID");
  h=harness();h.res={status:503,body:{ok:false,code:"RECEIPT_UNKNOWN"}};ck(!(await h.client.submit())&&h.client.getState().phase==="uncertain","25 backend unknown");
  h=harness();h.res={status:503,body:{ok:false,code:"TEMPORARILY_UNAVAILABLE"}};ck(!(await h.client.submit())&&h.client.getState().phase==="uncertain","26 conservative unavailable response");
  h=harness();h.res={status:409,body:{ok:false,code:"REQUEST_CONFLICT"}};ck(!(await h.client.submit())&&h.client.getState().phase==="conflict"&&!(await h.client.submit())&&h.posts().length===1,"27 conflict no overwrite or retry");
  h=harness();h.res={status:200,body:{...receipt.body,detail:"private"}};ck(!(await h.client.submit())&&h.client.getState().phase==="uncertain","28 extra fields not trusted");
  h=harness();h.res={status:403,body:{ok:false,code:"VERIFICATION_FAILED"}};ck(!(await h.client.submit())&&h.client.getState().phase==="ready","29 server token failure safe");
  for(const lang of ["en","ja"]){h=harness({...cfg,lang});h.raw={...base,lang};ck(await h.client.submit()&&h.posts()[0].lang===lang,"language "+lang)}
  h=harness({...cfg,lang:"ja"});ck(!(await h.client.submit())&&h.client.getState().code==="INVALID_INPUT","32 locale consistency");
  return out;
}
const results=await frontendTests_();
await import("./test-release.mjs");
for(const r of results)console.log("PASS "+r);
console.log("PASS "+results.length+" frontend core cases");
