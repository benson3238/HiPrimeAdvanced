const fs=require('fs'),pathlib=require('path');
async function mock(page){
  await page.route("**/*", async r=>{
    let u=new URL(r.request().url());
    if(u.origin!=='https://cnxpwr.com') return r.abort();
    let key=u.pathname.slice(1);
    if(!key||key.endsWith('/'))key+='index.html';
    let f=pathlib.resolve(root,key);
    if(!f.startsWith(root+pathlib.sep)||!fs.existsSync(f))return r.fulfill({status:404,body:""});
    return r.fulfill({path:f});
  });
}

const {chromium}=require('playwright'), assert=require('node:assert/strict');
const root=pathlib.resolve(__dirname,'..');
const base='https://cnxpwr.com';
const paths=[...fs.readFileSync(pathlib.join(root,'sitemap.xml'),'utf-8').matchAll(/<loc>([^<]+)/g)].map(x=>x[1]);
const productKeys=['generator','microgrid','rental','charging','motor','uav-power'];
async function test(){
 const b=await chromium.launch({channel:process.env.CHROME_CHANNEL||'chrome',headless:true});
 try{
 const errors=[];
 assert.equal(paths.length,42);
 const widths=[320,361,375,390,768,1024,1280,1920];
 let count=0;
 async function testWidth(w){
  const page=await b.newPage({viewport:{width:w,height:900},reducedMotion:'reduce'});
  page.setDefaultTimeout(5000);
  page.on('pageerror',err=>errors.push(err.message));
  await mock(page);
  for(const path of paths){
   await page.goto(path);
   const defects=await page.evaluate(async()=>{
     const fails=[];
     if(document.documentElement.scrollWidth>innerWidth)fails.push('page overflow '+document.documentElement.scrollWidth);
     const hdr=document.querySelector('.hdr');
     if(hdr.scrollWidth>hdr.offsetWidth)fails.push('header overflow');
     if(document.querySelectorAll('h1').length!==1)fails.push('heading');
     await Promise.all(Array.from(document.images).map(async im=>{im.loading='eager';try{await im.decode()}catch{fails.push(im.src)}}));
     const main=document.querySelector('main');
     for(let a of main.querySelectorAll('a[href^="#"]')){
       if(!document.getElementById(a.hash.slice(1)))fails.push('broken anchor '+a.href);
     }
     const locale=document.documentElement.lang;
     const headings={'zh-TW':'國際交流與合作',en:'International collaboration',ja:'国際交流と提携'};
     const newsHeadings={'zh-TW':'最新消息與技術實績',en:'News & technical achievements',ja:'ニュース・技術実績'};
     const prefix={'zh-TW':'/',en:'/en/',ja:'/jp/'}[locale];
     const pathname=new URL(location.href).pathname;
     if(pathname===prefix){
       for(const [selector,count] of [['.home-picker button',4],['.home-service',2],['.system-card',4],['.technology-card',4],['.system-copy li',0],['#contact .app-contact-link',5],['#service-rental figcaption',1],['figcaption',1]]){
         if(main.querySelectorAll(selector).length!==count)fails.push('home content '+selector);
       }
       for(const selector of ['.technology-grid','.home-services','.home-picker']){
         const expected=selector==='.home-picker'?(innerWidth<=700?2:4):
           innerWidth<=700?1:selector==='.technology-grid'&&innerWidth>=1024?4:2;
         const cols=getComputedStyle(main.querySelector(selector)).gridTemplateColumns.split(' ').length;
         if(cols!==expected)fails.push('home grid '+selector+' '+cols);
       }
     }
     const application=document.querySelector('.nav a[href="'+prefix+'applications/"]');
     if(application?.nextElementSibling?.getAttribute('href')!==prefix+'news/')fails.push('News must follow Applications in navigation');
     if(!pathname.endsWith('/news/')){
       if(main.querySelector('.updates, .news-grid, #collaboration, [id^="event-"]'))fails.push('collaboration must not remain on homepage/products or About');
       if([...main.querySelectorAll('h1,h2,h3')].some(n=>[headings[locale],newsHeadings[locale]].includes(n.textContent.trim())))fails.push('collaboration heading remained outside News');
     }
     if(pathname.endsWith('/news/')){
       const dates=['2026-12','2026-11','2026-10','2026-05-13','2026-03-12','2026-02-18'];
       if(main.querySelector('h1')?.textContent!==newsHeadings[locale])fails.push('combined News heading');
       if(main.querySelectorAll('.news-grid').length!==1||main.querySelectorAll('.news-card').length!==6)fails.push('combined News duplicates or missing events');
       if(JSON.stringify([...main.querySelectorAll('.news-grid time')].map(n=>n.dateTime))!==JSON.stringify(dates))fails.push('combined News chronology');
     }
     if(document.querySelector('.news-grid')){
       const columns=getComputedStyle(document.querySelector('.news-grid')).gridTemplateColumns.split(' ').length;
       if(columns!==(innerWidth<=760?1:2))fails.push('news responsive columns '+columns);
       if(main.querySelectorAll('.news-figure figcaption').length!==1)fails.push('one exhibition caption only');
     }
     if(document.querySelector('.system-grid')){
       if(main.querySelectorAll('.system-card').length!==4)fails.push('four systems');
       const cols=getComputedStyle(document.querySelector('.system-grid')).gridTemplateColumns.split(' ').length;
       if(cols!==(innerWidth<=700?1:pathname===prefix&&innerWidth>=1024?4:2))fails.push('system columns '+cols);
       if(pathname===prefix+'products/'&&[...main.querySelectorAll('.system-card')].some(c=>c.querySelectorAll('.suite-points li').length!==3))fails.push('three highlights per product on Products');
       const charger=main.querySelector('#system-mobile-5kw .system-model')?.textContent||'';
       const generator=main.querySelector('#system-h2-5000 .system-model')?.textContent||'';
       if(!charger.includes('HC-5000')||!charger.includes('5kW')||charger.includes('H2-5000'))fails.push('charger model');
       if(!generator.includes('H2-5000')||generator.includes('HC-5000'))fails.push('generator model');
     }
     if(!document.querySelector('.site-footer')?.textContent.includes('HC-5000'))fails.push('charger missing in footer');
     if(pathname===prefix+'contact/'&&!main.querySelector('option[value="charging"]')?.textContent.includes('HC-5000'))fails.push('charger inquiry label');
     if(document.querySelector('.technology-grid')&&main.querySelectorAll('.technology-card').length!==4)fails.push('four technologies');
     if(document.querySelector('.scenario-grid')){
       if(main.querySelectorAll('.scenario-card').length!==12)fails.push('twelve scenarios');
       if(main.querySelectorAll('.scenario-equipment').length!==12)fails.push('twelve equipment labels');
       if(main.querySelectorAll('.scenario-copy h4 a[href]').length!==12)fails.push('twelve scenario destinations');
       for(const frame of main.querySelectorAll('.suite-media-scenario')){
         const box=frame.getBoundingClientRect();if(Math.abs(box.width/box.height-16/9)>.02)fails.push('scenario frame must be 16:9');
       }
       const cols=getComputedStyle(document.querySelector('.scenario-grid')).gridTemplateColumns.split(' ').length;
       if(cols!==(innerWidth<=700?1:innerWidth<1200?2:4))fails.push('scenario columns '+cols);
     }
     if(getComputedStyle(document.body).backgroundColor!=='rgb(250, 251, 253)')fails.push('global mist-white background');
     if([...document.querySelectorAll('.brand-identity')].length!==2||[...document.querySelectorAll('.brand-identity')].some(el=>el.textContent.trim()!=='CHONEX POWER | 崇瀚動能'))fails.push('literal global brand identity');
     if(getComputedStyle(document.body).color!=='rgb(26, 34, 48)')fails.push('global navy text');
     for(const el of main.querySelectorAll('section,article,aside')){
       const values=getComputedStyle(el).backgroundColor.match(/[\d.]+/g)?.map(Number);
       if(values&&values.length>=3&&(values.length<4||values[3]>0)&&Math.max(...values.slice(0,3))<200)fails.push('dark panel '+el.className);
     }
     return fails;
   });
   count++;
   if(defects.length)errors.push([w,path,defects]);
  }
  await page.close();
 }
 for(let i=0;i<widths.length;i+=2)await Promise.all(widths.slice(i,i+2).map(testWidth));
 console.log('Layout, images, global theme and complete suite:',count,'views',errors);
 const p=await b.newPage({viewport:{width:375,height:840},reducedMotion:'reduce'});
 p.setDefaultTimeout(5200);await mock(p);
 for(let prefix of ['/','/en/','/jp/']){
  let home=base+prefix;
  await p.goto(home);
  await p.locator('.mnav summary').click();
  await p.locator('.mnav-panel a[href$="/products/"]').click();
  await p.waitForURL(home+'products/');
  assert.equal(await p.locator('.mnav[open]').count(),0);
  assert.match(await p.locator('#system-mobile-5kw .system-model').innerText(),/HC-5000/);
  await p.goto(home);
  await p.locator('.home-picker button[aria-controls="preview-mobile-5kw"]').click();
  assert.match(await p.locator('.home-picker button[aria-pressed="true"]').innerText(),/HC-5000/);
  await p.locator('.home-message a[href="#products"]').click();
  assert.equal(p.url(),home+'#products');
  await p.locator('#system-mobile-5kw .more').click();
  await p.waitForURL(home+'products/#system-mobile-5kw');
  await p.goto(home);
  await p.locator('#system-fc-6000 .more').click();
  await p.waitForURL(home+'products/#system-fc-6000');
  await p.goto(home+'products/');
  assert.equal(p.url(),home+'products/');
  assert.equal(await p.locator('#products .updates, #products #collaboration, #products [id^="event-"]').count(),0);
  const suiteCta=await p.locator('.suite-cta a').getAttribute('href');
  assert.equal(suiteCta,prefix+'contact/?product=other&purpose=evaluation');
  let links=[home+'contact/?product=other&purpose=evaluation'];
  assert.equal(await p.locator('main .updates').count(),0);
  await p.goto(home+'about/');
  assert.equal(await p.locator('main .updates, main #collaboration, main [id^="event-"]').count(),0);
  for(let [fragment,dest] of [['#products','#products'],['#technology','#technology'],['#applications','applications/'],['#news','news/'],['#tests','news/']]){
   await p.goto(home+fragment);
   await p.waitForURL(home+dest);
   await p.goto(home);
   await p.evaluate(f=>{location.hash=f},fragment);
   await p.waitForURL(home+dest);
  }
  await p.goto(home);
  await p.locator('.mnav summary').click();
  await p.locator('.mnav-panel a[href$="/news/"]').click();
  await p.waitForURL(home+'news/');
  assert.equal(await p.locator('main .news-card').count(),6);
  for(let key of productKeys){
   await p.goto(home+key+'/');
   const set=[...new Set(await p.locator('main .btns a').evaluateAll(l=>l.map(a=>a.href)))];
   let purposes=key==='rental'?['rental']:key==='microgrid'?['evaluation']:['quote','datasheet'];
   assert.deepEqual(set,purposes.map(x=>home+'contact/?product='+key+'&purpose='+x));
   links.push(...set);
  }
  for(let url of links){
   await p.goto(url);
   let q=new URL(url).searchParams;
   assert.equal(await p.locator('select').inputValue(),q.get('product'));
   assert.equal(await p.locator('[name=purpose]:checked').inputValue(),q.get('purpose'));
   for(let link of await p.locator('.langs a').evaluateAll(aa=>aa.map(a=>a.href))){
    let s=new URL(link).searchParams;
    assert.equal(s.get('product')||'',q.get('product')||'');
    assert.equal(s.get('purpose'),q.get('purpose'));
   }
  }
  await p.goto(home+'contact/?product=bad&purpose=bad&name=ignore');
  assert.equal(await p.locator('.langs a[href*="?"]').count(),0);
  assert.equal(await p.locator('#cnx-online').count(),0);
  await p.evaluate(()=>{window.attempts=[];navigation.addEventListener('navigate',e=>{e.preventDefault();attempts.push(e.destination.url)})});
  const submit=p.locator('form button[type=submit]');
  const fields={company:'A & B',country:'TW',name:'測試',email:'qa+test@example.invalid',when:'TBD',qty:'2',phone:'+000',message:'試験 & test\n#2 + 50%'};
  for(let [k,v] of Object.entries(fields))await p.locator('[name='+k+']').fill(v);
  for(let k of ['company','country','name','email']){
   let input=p.locator('[name='+k+']');
   await input.fill(k==='email'?'bad':'   ');await submit.click();
   assert.equal(await p.evaluate(()=>document.activeElement.name),k);await input.fill(fields[k]);
  }
  await submit.click();assert.equal(await p.evaluate(()=>document.activeElement.name),'product');
  await p.selectOption('select','charging');await submit.click();
  assert.equal(await p.evaluate(()=>document.activeElement.name),'purpose');
  assert.equal(await p.evaluate(()=>attempts.length),0);
  await p.check('input[value=rental]');await p.check('input[value=oem]');
  assert.ok(!await p.locator('#purpose-err').isVisible());
  await submit.click();
  const attempts=await p.evaluate(()=>window.attempts);assert.equal(attempts.length,1);
  const draft=new URL(attempts[0]);
  const cfg=await p.locator('form').evaluate(el=>JSON.parse(el.dataset.cfg));
  assert.equal(draft.protocol,'mailto:');assert.equal(draft.pathname,cfg.email);
  const product=await p.locator('option:checked').textContent();
  assert.equal(draft.searchParams.get('subject'),cfg.subject.replace('{product}',product));
  for(let val of [...Object.values(fields),product])assert.ok(draft.searchParams.get('body').replaceAll('\r','').includes(val));
  console.log('PASS mobile menu, 15 presets, language switch, validation and intercepted mailto',prefix);
 }
 const posts=[];
 await p.route('**/api/inquiry/config',r=>r.fulfill({json:{enabled:true,siteKey:"0x"+"Q".repeat(20)}}));
 await p.route('**/api/inquiry',r=>{posts.push(r.request().postDataJSON());return r.fulfill({json:{ok:true,inquiryId:'CNX-RFQ-20261214-0001',duplicate:false}})});
 await p.route('**/turnstile/v0/api.js*',r=>r.fulfill({contentType:'application/javascript',body:"\nwindow.__cnxChallenges=[];\nwindow.turnstile={\n  ready(cb){cb()},\n  render(el,opts){\n    const n=window.__cnxChallenges.push({action:opts.action,cData:opts.cData,sitekey:opts.sitekey});\n    const x=document.createElement('div');x.textContent='Mock verification';x.style.width='150px';el.appendChild(x);\n    setTimeout(()=>opts.callback('mock-token-'+n),30);\n    return 'mock-widget-'+n;\n  },\n  remove(){}\n};\n"}));
 await p.setViewportSize({width:320,height:900});
 for(let prefix of ['/','/en/','/jp/']){
  for(let [key,purpose] of [['rental','rental'],['charging','oem']]){
   await p.goto(base+prefix+'contact/?product='+key+'&purpose='+purpose);
   await p.waitForSelector('#cnx-online[data-phase=ready]');
   for(let [k,v] of Object.entries({company:'Fictional Co.',country:'TW',name:'QA',email:'qa@example.org'}))
    await p.locator('[name='+k+']').fill(v);
   await p.locator('#cnx-online button').click();
   await p.waitForSelector('#cnx-online[data-phase=received]');
   assert.equal(posts.at(-1).product,key);assert.deepEqual(posts.at(-1).purposes,[purpose]);
   assert.ok(await p.locator('#cnx-online [role=status]').innerText().then(t=>t.includes('CNX-RFQ-20261214-0001')));
   assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=320));
  }
 }
 assert.equal(posts.length,6);
 console.log('PASS 6 mocked online inquiry receipts, all requests intercepted');
 assert.deepEqual(errors,[]);
 }finally{await b.close()}
}
test().catch(e=>{console.error(e);process.exitCode=1});
