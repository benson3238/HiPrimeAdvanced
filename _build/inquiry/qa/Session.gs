// Only install in the dedicated QA project. Use its no-mail manifest.
// Manual functions are never callable via the web-app doPost entry point.
function openB09TestWindow() {
  return lockGas_(()=>{
    const props=PropertiesService.getScriptProperties();
    const cfg=config_(),id=props.getProperty("CNX_QA_SHEET_ID");
    if(!cfg.owner||cfg.owner!==Session.getEffectiveUser().getEmail())fail_("WRONG_ACCOUNT");
    if(!id||cfg.mode==="production"||cfg.sendManager||cfg.sendCustomer||
       (cfg.sheetId&&cfg.sheetId!==id))fail_("QA_ONLY");
    inspectRows_(storeGas_({...cfg,mode:"test",sheetId:id}).list(),"",dateKey_(Date.now()));
    const old=props.getProperty("CNX_QA_UNTIL");
    if(old&&Number(old)>Date.now()&&cfg.mode==="test")fail_("QA_ALREADY_ACTIVE");
    const until=String(Date.now()+3600000);
    const key=until+"."+Utilities.getUuid()+Utilities.getUuid();
    props.setProperties({CNX_SHEET_ID:id,CNX_MODE:"test",CNX_QA_UNTIL:until,
      CNX_RELAY_SECRET:key,CNX_QA_ACCESS:signGas_("CHONEX QA access v1",key),
      CNX_SEND_MANAGER:"false",CNX_SEND_CUSTOMER:"false"});
    try{verifyRuntime_()}catch(e){props.setProperty("CNX_MODE","disabled");throw e}
    console.log("PASS QA ONLY | 60 minutes | no mail | test file verified");
  });
}
function closeB09TestWindow() {
  return lockGas_(()=>{
    const props=PropertiesService.getScriptProperties(),cfg=config_();
    if(!cfg.owner||cfg.owner!==Session.getEffectiveUser().getEmail()||
       cfg.mode==="production"||!props.getProperty("CNX_QA_SHEET_ID"))fail_("QA_ONLY");
    props.setProperty("CNX_MODE","disabled");
    for(const k of ["CNX_RELAY_SECRET","CNX_QA_ACCESS","CNX_QA_UNTIL"])props.deleteProperty(k);
    if(config_().mode!=="disabled"||config_().secret||props.getProperty("CNX_QA_ACCESS"))
      fail_("CLOSE_FAILED");
    console.log("PASS QA CLOSED | disabled | ephemeral keys cleared");
  });
}
// The shared Code.gs doPost handler calls this guard when installed.
function testWindowAllowed_(cfg){
  const props=PropertiesService.getScriptProperties();
  const until=props.getProperty("CNX_QA_UNTIL");
  const now=Date.now();
  return cfg.mode==="test"&&cfg.sheetId===props.getProperty("CNX_QA_SHEET_ID")&&
    !cfg.sendCustomer&&!cfg.sendManager&&/^\d{13}$/.test(until||"")&&
    Number(until)>now&&Number(until)<=now+3600000&&cfg.secret.startsWith(until+".");
}
