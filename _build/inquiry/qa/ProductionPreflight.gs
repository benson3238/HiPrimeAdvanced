// Owner-only editor preflight. Never include QA helpers in a public Web App version.
// Run only in the independent production project, before any deployment.
function runProductionPreflight() {
  const cfg=config_();
  if(typeof testWindowAllowed_==="function")fail_("QA_PROJECT_NOT_PRODUCTION");
  if(cfg.mode!=="disabled"||cfg.sendManager||cfg.sendCustomer)fail_("PREFLIGHT_REQUIRES_DISABLED");
  if(!cfg.owner||Session.getEffectiveUser().getEmail()!==cfg.owner)fail_("WRONG_ACCOUNT");
  if(!cfg.sheetId)fail_("CONFIG_INVALID");
  if(signGas_("The quick brown fox jumps over the lazy dog","key")!=="f7bc83f430538424b13298e6aa6fb143ef4d59a14946175997479dbc2d1a3cd8")
    fail_("HMAC_SELF_TEST_FAILED");
  let existing;
  try {
    // Force the FORMAL title check while the runtime itself remains disabled.
    const store=storeGas_({...cfg,mode:"production"});
    existing=store.list();
    inspectRows_(existing,"",dateKey_(Date.now()));
  } catch(e) {
    const code=e&&e.message;
    fail_(["SCHEMA_MISMATCH","CAPACITY","DATA_INTEGRITY"].includes(code)?code:"FORMAL_FILE_ACCESS_FAILED");
  }
  const result={ok:true,mode:"disabled",headerColumns:CNX_HEADERS.length,
    existingRecords:existing.slice(1).filter(r=>r.some(v=>v!==""&&v!==null&&v!==undefined)).length,
    writePerformed:false,mailSent:false};
  console.log("B09 PROD PREFLIGHT "+JSON.stringify(result));
  return result;
}
