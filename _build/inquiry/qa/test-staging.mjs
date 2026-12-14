import {runStaging,fixture} from "./staging.mjs";
import {signRelay_} from "../worker/worker.mjs";
import {readFileSync} from "node:fs";
import {randomUUID,createHmac,webcrypto} from "node:crypto";
import vm from "node:vm";
import assert from "node:assert/strict";
if(!globalThis.crypto)Object.defineProperty(globalThis,"crypto",{value:webcrypto});
const src=p=>readFileSync(new URL(p,import.meta.url),"utf8");
const values=new Map([["CNX_OWNER_EMAIL","qa@example.invalid"],["CNX_QA_SHEET_ID","isolated"]]);
const props={getProperty:k=>values.get(k)??null,setProperties:o=>Object.entries(o).forEach(([k,v])=>values.set(k,v)),setProperty:(k,v)=>values.set(k,v),deleteProperty:k=>values.delete(k)};
const ctx=vm.createContext({PropertiesService:{getScriptProperties:()=>props},Session:{getEffectiveUser:()=>({getEmail:()=>values.get("CNX_OWNER_EMAIL")})},Utilities:{getUuid:randomUUID,Charset:{UTF_8:"UTF-8"},computeHmacSha256Signature:(msg,key)=>Array.from(createHmac("sha256",key).update(msg).digest())},LockService:{getScriptLock:()=>({tryLock:()=>true,releaseLock:()=>{}})}});
vm.runInContext(src("../Code.gs")+"\n"+src("./Session.gs"),ctx);
const rows=[vm.runInContext("CNX_HEADERS.slice()",ctx)];
ctx.storeGas_=cfg=>({capacity:1000,list:()=>rows,write:(i,row)=>{assert.equal(cfg.sheetId,"isolated"); rows[i-1]=row},read:i=>rows[i-1]});
ctx.json_=o=>o;
assert.equal(ctx.doPost({}).code,"DISABLED");
ctx.openB09TestWindow();
assert.throws(()=>ctx.openB09TestWindow(),/QA_ALREADY_ACTIVE/);
assert(ctx.testWindowAllowed_(ctx.config_()));
assert(!ctx.testWindowAllowed_({...ctx.config_(),sheetId:"other"}));
assert(!ctx.testWindowAllowed_({...ctx.config_(),mode:"production"}));
const host="qa.fake.workers.dev",key="0x"+"X".repeat(20),base="https://"+host;
const env={CNX_RELAY_SECRET:values.get("CNX_RELAY_SECRET"),CNX_APP_SCRIPT_URL:"https://script.google.com/macros/s/test/exec",TURNSTILE_SECRET_KEY:"offline"};
const pin=values.get("CNX_QA_ACCESS");
assert.equal(await signRelay_("CHONEX QA access v1",env.CNX_RELAY_SECRET),pin);
const go=(path,opts={},e=env)=>runStaging(new Request(base+path,opts),e,host,key);
assert.equal((await go("/",{},{...env,CNX_RELAY_SECRET:"1."+randomUUID()})).status,404);
assert.equal((await go("/qa.js")).status,404);
assert.equal((await go("/api/inquiry")).status,404);
assert.equal((await go("/session",{method:"POST",body:"access="+pin})).status,404);
const post={method:"POST",headers:{Origin:base}};
assert.equal((await go("/session",{...post,body:"access=no"})).status,404);
const session=await go("/session",{...post,body:"access="+pin});
assert.equal(session.status,303);
const cookie=session.headers.get("Set-Cookie").split(";")[0];
const get={headers:{cookie}};
const html=await (await go("/",get)).text();
const script=await (await go("/qa.js",get)).text();
assert(html.includes("data-lang")&&!html.includes(pin)&&!script.includes(env.CNX_RELAY_SECRET));
new vm.Script(script);
let posts=0,n=0;
const fakeFetch=async(url,options)=>{
  assert.equal(options.redirect,"manual");
  if(url==="https://challenges.cloudflare.com/turnstile/v0/siteverify"){
    const token=JSON.parse(options.body).response;
    if(token==="invalid-qa-probe")return Response.json({success:false,"error-codes":["invalid-input-response"]});
    assert(token.startsWith("fixture_"));n++;
    return Response.json({success:true,hostname:host,cdata:token.slice(8),action:"cnx_inquiry"});
  }
  assert.equal(url,env.CNX_APP_SCRIPT_URL);if(JSON.parse(options.body).body!=="{}")posts++;
  return Response.json(ctx.doPost({postData:{contents:options.body}}));
};
const realFetch=globalThis.fetch;
globalThis.fetch=fakeFetch;
try{
  assert.equal((await go("/diagnostics",post)).status,404);
  const d=await (await go("/diagnostics",{method:"POST",headers:{Origin:base,Cookie:cookie}})).json();
  assert.equal(d.turnstile,"invalid-input-response");assert.equal(d.script,"INVALID_INPUT");
  assert.equal(rows.length,1);assert.equal(posts,0);
  assert(!JSON.stringify(d).includes(env.CNX_RELAY_SECRET));
  console.log("PASS operator-only negative controls cannot create inquiries");
  function submit(row){
    return go("/api/inquiry",{method:"POST",headers:{Cookie:cookie,Origin:base,"Content-Type":"application/json","CF-Connecting-IP":"192.0.2.1"},body:JSON.stringify({...row,turnstileToken:"fixture_"+row.requestId})});
  }
  assert.equal((await submit({...fixture("en"),company:"changed"})).status,404);
  assert.equal(posts,0);
  for(const lang of ["zh-TW","zh-TW","en","ja"]){
    const res=await submit(fixture(lang));
    assert.equal(res.status,200);
    const json=await res.json();
    assert.equal(json.duplicate,posts===2);
  }
  assert.equal(rows.length,4);assert.equal(posts,4);assert.equal(n,4);
  ctx.closeB09TestWindow();
  assert.equal(ctx.doPost({}).code,"DISABLED");
  assert(!values.has("CNX_RELAY_SECRET")&&!values.has("CNX_QA_ACCESS"));
  console.log("PASS offline QA: time window, session, fixed input, HMAC, 3 locales, retry and closure");
}finally{globalThis.fetch=realFetch}
