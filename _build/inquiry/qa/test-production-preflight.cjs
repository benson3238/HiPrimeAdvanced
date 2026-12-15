// Offline proof of read-only, fail-closed production preflight behavior.
const vm=require('node:vm'), fs=require('node:fs'), assert=require('node:assert/strict'), crypto=require('node:crypto');
const ctx=vm.createContext({console:{log:()=>{}},Utilities:{Charset:{UTF_8:'UTF-8'},computeHmacSha256Signature:(m,k)=>Array.from(crypto.createHmac('sha256',k).update(m).digest())},Session:{getEffectiveUser:()=>({getEmail:()=>owner})}});
vm.runInContext(fs.readFileSync(__dirname+'/../Code.gs','utf8')+'\n'+fs.readFileSync(__dirname+'/ProductionPreflight.gs','utf8'),ctx);
let owner='qa@example.invalid',config={mode:'disabled',owner,sheetId:'formal',sendManager:false,sendCustomer:false},called=0;
ctx.config_=()=>config;
const header=vm.runInContext('CNX_HEADERS.slice()',ctx);
ctx.storeGas_=c=>{assert.equal(c.mode,'production');assert.equal(config.mode,'disabled');called++;return {list:()=>[header],write:()=>{throw Error('must not write')},status:()=>{throw Error('must not write')}}};
const run=()=>ctx.runProductionPreflight();
assert.equal(run().ok,true);assert.equal(run().writePerformed,false);assert.equal(run().mailSent,false);
for (const patch of [{mode:'test'},{mode:'production'},{sendManager:true},{sendCustomer:true}]) {config={...config,...patch};assert.throws(run,/PREFLIGHT_REQUIRES_DISABLED/);config={mode:'disabled',owner,sheetId:'formal',sendManager:false,sendCustomer:false};}
owner='wrong';assert.throws(run,/WRONG_ACCOUNT/);owner=config.owner;
config.sheetId='';assert.throws(run,/CONFIG_INVALID/);config.sheetId='formal';
ctx.testWindowAllowed_=()=>false;assert.throws(run,/QA_PROJECT_NOT_PRODUCTION/);delete ctx.testWindowAllowed_;
ctx.storeGas_=()=>{throw Error('permission denied: private ID')};assert.throws(run,/FORMAL_FILE_ACCESS_FAILED/);
ctx.storeGas_=()=>{throw Error('SCHEMA_MISMATCH')};assert.throws(run,/SCHEMA_MISMATCH/);
ctx.storeGas_=()=>({list:()=>[['wrong']]});assert.throws(run,/SCHEMA_MISMATCH/);
assert.equal(called,3);
console.log('PASS editor-only preflight, read-only production target, disabled and mail gates, wrong account, QA project, missing config, permission/schema failures');
