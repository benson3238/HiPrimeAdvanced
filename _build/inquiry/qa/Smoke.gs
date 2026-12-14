// QA project ONLY. Pair with Code.gs + qa/appsscript.json.
// Set CNX_OWNER_EMAIL privately before running. No messages or deployment.
// Creates one private spreadsheet under drive.file. Reuse its ID on reruns.
function runIsolatedQA() {
  return lockGas_(() => {
    const props=PropertiesService.getScriptProperties();
    const owner=props.getProperty("CNX_OWNER_EMAIL");
    if(!owner||Session.getEffectiveUser().getEmail()!==owner)fail_("WRONG_ACCOUNT");
    if(!["disabled","test"].includes(config_().mode)||config_().sendManager||config_().sendCustomer)
      fail_("QA_ONLY");
    let id=props.getProperty("CNX_QA_SHEET_ID");
    if(!id){
      if(props.getProperty("CNX_QA_CREATE_STARTED")||config_().sheetId)fail_("CHECK_EXISTING_QA");
      props.setProperty("CNX_QA_CREATE_STARTED","true");
      const book=Sheets.Spreadsheets.create({
        properties:{title:CNX_TEST_TITLE,timeZone:"Asia/Taipei",locale:"zh_TW"},
        sheets:[{properties:{title:CNX_TAB,gridProperties:{rowCount:1000,columnCount:23,frozenRowCount:1}},
          data:[{rowData:[{values:CNX_HEADERS.map(h=>({userEnteredValue:{stringValue:h}}))}]}]}]
      });
      if(!book||!book.spreadsheetId)fail_("CHECK_EXISTING_QA");
      id=book.spreadsheetId;
      props.setProperty("CNX_QA_SHEET_ID",id);
    }
    if(config_().sheetId&&config_().sheetId!==id)fail_("CHECK_EXISTING_QA");
    // No persistent relay secret and no doPost endpoint are needed for this check.
    const cfg={owner,sheetId:id,mode:"test",secret:Utilities.getUuid()+Utilities.getUuid(),
               sendCustomer:false,sendManager:false};
    if(signGas_("The quick brown fox jumps over the lazy dog","key")!=="f7bc83f430538424b13298e6aa6fb143ef4d59a14946175997479dbc2d1a3cd8")
      fail_("HMAC_SELF_TEST_FAILED");
    const p={requestId:"734d60d1-7005-41ec-bcf0-76f518abae22",lang:"zh-TW",company:"CHONEX QA",
      country:"TW",name:"QA",email:"qa@example.invalid",product:"generator",
      purposes:["quote","evaluation"],message:"=1+1",phone:"+0000"};
    let sent=0;
    const deps={owner:()=>Session.getEffectiveUser().getEmail(),now:()=>Date.now(),sign:signGas_,
      open:storeGas_,lock:f=>f(),mail:()=>{sent++;fail_("NO_MAIL")}};
    const call=(v,tamper=false)=>{
      const ts=Date.now(),body=JSON.stringify(v);
      const sig=signGas_(String(ts)+"\n"+body,cfg.secret);
      return handle_(JSON.stringify({v:1,ts,body:tamper?body+" ":body,sig}),cfg,deps);
    };
    const before=storeGas_(cfg).list();
    const old=inspectRows_(before,p.requestId,dateKey_(Date.now())).hit;
    if(call(p,true).code!=="UNAUTHORIZED"||call({...p,email:"qa@example.org"}).code!=="TEST_ONLY")
      fail_("QA_VALIDATION");
    const first=call(p),again=call(p);
    if(!first.ok||first.duplicate!==!!old||!again.ok||!again.duplicate||
      again.inquiryId!==first.inquiryId||call({...p,company:"QA 2"}).code!=="REQUEST_CONFLICT")fail_("QA_RETRY");
    const rows=storeGas_(cfg).list();
    const hit=inspectRows_(rows,p.requestId,dateKey_(Date.now())).hit;
    if(!hit||rows.length!==before.length+(old?0:1)||!samePayload_(hit.row,normalize_(p,"test"))||
       hit.row[9]!=="=1+1"||hit.row[12]!=="+0000"||sent!==0)fail_("QA_READBACK");
    console.log("PASS CHONEX QA | HMAC | RAW | 23 columns | duplicate | conflict | no mail | "+first.inquiryId);
  });
}
