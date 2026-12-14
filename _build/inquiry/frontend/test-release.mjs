// No network. Exercise the exact production request/receipt contract and
// a real Worker WebCrypto signature against an independent Node HMAC verifier.
import {readFileSync} from "node:fs";
import {createHmac, webcrypto} from "node:crypto";
import vm from "node:vm";
import assert from "node:assert/strict";
import {createInquiryClient_,productionAllowed_} from "./inquiry-core.mjs";
import {relay_,signRelay_,fetchRelay_} from "../worker/worker.mjs";
if(!globalThis.crypto)Object.defineProperty(globalThis,"crypto",{value:webcrypto});
const ctx=vm.createContext({});
const source=f=>readFileSync(new URL(f,import.meta.url),"utf8");
vm.runInContext(source("../Code.gs"),ctx);
vm.runInContext(source("../qa/Smoke.gs"),ctx);
const manifest=JSON.parse(source("../qa/appsscript.json"));
assert.deepEqual(manifest.oauthScopes.map(s=>s.split("/").pop()).sort(),["drive.file","userinfo.email"]);
const props=new Map(),ms=Date.UTC(2026,11,14,15,59,59);
const properties={getProperty:k=>props.get(k)??null,setProperty:(k,v)=>props.set(k,v)};
for(const invalid of ["","0","01","51","20.5","1e2"]){
  props.set("CNX_DAILY_MAIL_LIMIT",invalid);
  assert.throws(()=>ctx.reserveMail_(properties,ms),/MAIL_DISABLED/);
}
props.set("CNX_DAILY_MAIL_LIMIT","50");
for(let i=0;i<50;i++)ctx.reserveMail_(properties,ms);
assert.throws(()=>ctx.reserveMail_(properties,ms),/MAIL_QUOTA/);
ctx.reserveMail_(properties,ms+1000);
assert.deepEqual(JSON.parse(props.get("CNX_MAIL_USAGE")),{day:"20261215",count:1});
props.set("CNX_MAIL_USAGE","malformed");
assert.throws(()=>ctx.reserveMail_(properties,ms),/MAIL_QUOTA/);
console.log("PASS mail limit, rollover, invalid configuration and QA scopes");
const origin="https://cnxpwr.com",siteKey="0x"+"Q".repeat(20);
const cfg={origin,mode:"production",lang:"zh-TW",siteKey};
assert(productionAllowed_(cfg,origin));
for(const value of ["https://www.cnxpwr.com","https://qa.example.invalid","http://cnxpwr.com"]){
  assert(!productionAllowed_({...cfg,origin:value},value));
}
assert(!productionAllowed_({...cfg,siteKey:"1x00000000000000000000AA"},origin));
const id="123e4567-e89b-42d3-a456-426614174000",allow={limit:async()=>({success:true})};
const env={CNX_RELAY_MODE:"production",CNX_ENABLE_UI:"true",CNX_ORIGIN:origin,
  CNX_PUBLIC_SITE_KEY:siteKey,CNX_APP_SCRIPT_URL:"https://script.google.com/macros/s/mock/exec",
  TURNSTILE_SECRET_KEY:"mock-verifier",CNX_RELAY_SECRET:"offline-".repeat(6),
  CNX_IP_LIMITER:allow,CNX_RECIPIENT_LIMITER:allow,CNX_TOTAL_LIMITER:allow};
const get=async e=>(await fetchRelay_(new Request(origin+"/api/inquiry/config"),e)).json();
assert.deepEqual(await get(env),{enabled:true,siteKey});
for(const patch of [{CNX_ENABLE_UI:"false"},{CNX_RELAY_MODE:"test"},{CNX_PUBLIC_SITE_KEY:"mock"},
  {TURNSTILE_SECRET_KEY:"1x0000000000000000000000000000000AA"},{CNX_IP_LIMITER:null},{CNX_RELAY_SECRET:""}]){
  assert.deepEqual(await get({...env,...patch}),{enabled:false});
}
console.log("PASS exact production origin and config fail-closed, public key only");
const req={path:"/api/inquiry",search:"",method:"POST",origin,urlOrigin:origin,contentType:"application/json",ip:"192.0.2.1"};
const rows=[vm.runInContext("CNX_HEADERS.slice()",ctx)];
const store={capacity:1000,list:()=>rows,write:(i,row)=>{rows[i-1]=row},read:i=>rows[i-1]};
const owner="qa@example.invalid";
const gas={mode:"production",sheetId:"mock",owner,secret:env.CNX_RELAY_SECRET,sendManager:false,sendCustomer:false};
const deps={owner:()=>owner,open:()=>store,now:()=>ms,lock:f=>f(),sign:(s,k)=>createHmac("sha256",k).update(s).digest("hex")};
let challengeCount=0,backendCount=0;
const data={lang:cfg.lang,company:"QA 公司",name:"QA",country:"TW",email:"qa@example.org",product:"generator",purposes:["quote"],message:"=1+1"};
const client=createInquiryClient_(cfg,origin,{render:()=>{},collect:()=>data,uuid:()=>id,
  challenge:async()=>"token-"+(++challengeCount),post:async body=>{
    const result=await relay_(req,env,{sign:signRelay_,now:()=>ms,readRequest:async()=>JSON.stringify(body),
      verify:async()=>({success:true,hostname:"cnxpwr.com",action:"cnx_inquiry",cdata:id}),
      backend:async(url,envelope)=>{
        backendCount++;
        const out=ctx.handle_(envelope,gas,deps);
        assert.equal(out.ok,true);
        if(backendCount===1)throw Error("mock connection lost after write");
        return out;
      }});
    return result;
  }});
assert.equal(await client.submit(),false);
assert.equal(rows.length,2);
assert.equal(client.getState().phase,"uncertain");
assert.equal(await client.submit(),true);
assert.equal(client.getState().receiptId,rows[1][0]);
assert.equal(rows[1][9],"=1+1");
assert.equal(rows.length,2);
assert.equal(challengeCount,2);
assert.equal(backendCount,2);
assert.equal(await client.submit(),false);
assert.equal((await relay_(req,{...env,CNX_ENABLE_UI:"false"},{})).status,503);
const invalid=createInquiryClient_(cfg,origin,{render:()=>{},collect:()=>({...data,email:owner}),uuid:()=>id});
assert.equal(await invalid.submit(),false);
assert.equal(invalid.getState().code,"INVALID_INPUT");
console.log("PASS live-mode client / Worker / Apps Script offline: real HMAC, post-write timeout, retry, one mock row");

for(const [prefix,policy] of [["","結案日起保留兩年"],["en/","two years after"],["jp/","完了した日から2年間"]]){
  const privacy=source("../../../"+prefix+"privacy/index.html");
  assert(privacy.includes(policy)&&privacy.includes("Cloudflare Turnstile"));
  const contact=source("../../../"+prefix+"contact/index.html");
  assert(contact.includes("inquiry-live.mjs")&&!contact.includes("inquiry-preview.mjs"));
}
console.log("PASS three-language privacy, two-year review and production loader");

await import("../qa/test-staging.mjs");
