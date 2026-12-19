// Rebuild gallery pages and their entry points from the current CHONEX static site.
// Run from the repository root with node _build/application-galleries.cjs
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {groups,captions}=require('./application-galleries.json');
const root=path.resolve(__dirname,'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const save=(p,s)=>{const out=path.join(root,p);fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,s)};
const index='applications/index.html',origin='https://cnxpwr.com';
const escape=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const prose=s=>escape(s).replace(/\b(H2-5000|H2-80K|HC-5000|FC-6000)\b/g,'<span style="white-space:nowrap">$1</span>');
const url=g=>'/applications/'+g.slug+'/';
const model=m=>'/products/'+m.toLowerCase()+'/';
const more={'微電網整合':'/microgrid/','氫能微電網':'/microgrid/','設備租賃':'/rental/','SOFC＋PEMFC':'/technology/#technology-hybrid'};
const css='<link rel="stylesheet" href="/assets/v2/albums.css">';
const src=k=>k.startsWith('P')?'/assets/v2/scenes/'+k.slice(1)+'.webp'+(k==='P01'?'?v=h2-5000-relief':''):'/assets/v2/scenes/gallery/'+k.toLowerCase()+'.webp';
const picture=(k,alt,cl='',lazy=true)=>{
  const size=k.startsWith('P')?[960,540]:k==='T4'?[1536,864]:[1152,648];
  assert(fs.existsSync(path.join(root,src(k).split('?')[0])),k);
  return '<img'+(cl?' class="'+cl+'"':'')+' src="'+src(k)+'" width="'+size[0]+'" height="'+size[1]+'" alt="'+escape(alt)+'"'+(lazy?' loading="lazy"':'')+' decoding="async">';
};
let html=read(index);
const cardRE=/<article class="sc"[^>]*>[\s\S]*?<\/article>/g;
const blocks=html.match(cardRE);
assert.equal(blocks.length,12);
const originals=blocks.map(b=>b.match(/<img [^>]*alt="(.*?)"/)[1]);
const chip=(href,title)=>'<a class="chip" href="'+href+'">'+title+'</a>';
if(!html.includes(css))html=html.replace('<link rel="canonical"',css+'\n<link rel="canonical"');
html=html.replace('H2-5000<small>可攜式發電機</small>','H2-5000<small>氫燃料電池發電機</small>');
let cursor=0;
html=html.replace(cardRE,block=>{
  const number=String(++cursor).padStart(2,'0'),g=groups.find(x=>x.no===number);
  const id='scene-'+number;
  if(!g){
    let b=block.replace(/<article class="sc"(?: id="scene-\d+")?/,'<article class="sc" id="'+id+'"');
    if(number==='07')b=b.replace('/technology/#technology-sofc','/products/h2-5000/').replace('<span class="chip">SOFC 沼氣生質能整合</span>','');
    return b;
  }
  const n=g.groups.reduce((sum,a)=>sum+a[2].split(' ').length,0);
  const label=g.no==='01'?'救援 6 張 · 微電網 6 張':'查看 '+n+' 張';
  const alt=g.cover.startsWith('P')?originals[cursor-1]:captions[g.cover][0]+'（情境示意）';
  const options=g.models.map(m=>chip(model(m),g.no==='03'?m+' 氫燃料電池發電機':m));
  if(g.extra)options.push(chip(more[g.extra],g.extra));
  if(g.no==='02')for(const [tab,name] of g.groups.slice(1))options.push(chip(url(g)+'#'+tab,name));
  return `<article class="sc" id="${id}" data-m="${g.models.join(' ')}">
          <span class="sc-no">${number}</span>
          <h3><a href="${url(g)}">${escape(g.title)}</a></h3>
          <a class="photo-link" href="${url(g)}" aria-label="${escape(g.title)}，${label}">${picture(g.cover,alt,'sc-photo')}<span>${label} ↗</span></a>
          <p>${prose(g.copy)}</p>
          <div class="rec"><small>${['02','09'].includes(g.no)?'相關機型與技術':'推薦配置'}</small><div class="chips">${options.join('')}</div></div>
        </article>`;
});
if(!html.includes('class="scene-note"'))html=html.replace('<div class="grid" id="grid">','<p class="scene-note" style="margin:0 0 18px;color:var(--ink-3);font-size:14px">照片為應用情境示意。點選照片上的張數可查看各場域圖集。</p>\n      <div class="grid" id="grid">');
save(index,html);
let top=html.split('<main>')[0].replace(/  \/\* Intro \*\/[\s\S]*?<\/style>/,`  @media(max-width:1080px){.nav{display:none}}
  @media(max-width:720px){.wrap{padding:0 20px}}
</style>`);
const bottom=html.slice(html.indexOf('<!-- site-footer:start -->'));
const lightbox=`<dialog class="lightbox" aria-labelledby="photo-title">
  <div class="bar"><h2 id="photo-title" aria-live="polite"></h2><button type="button" class="close" autofocus>關閉 ×</button></div>
  <img alt="">
  <div class="bar">
    <p></p>
    <a class="original" target="_blank" rel="noopener" href="#">開啟大圖 ↗</a>
    <div class="controls"><button type="button" class="prev">← 上一張</button><span class="counter"></span><button type="button" class="next-photo primary">下一張 →</button></div>
  </div>
</dialog>
<script src="/assets/v2/albums.js"></script>`;
const frame=(k,i,lazy)=>{
 const [title,desc]=captions[k];
 return `<figure${k==='T4'?' class="wide"':''}>
          <a class="enlarge" href="${src(k)}" aria-label="放大${escape(title)}">${picture(k,title+'（情境示意）','',lazy||i>1)}</a>
          <figcaption><h3><span>${k}</span> ${escape(title)}</h3><p>${prose(desc)}</p></figcaption>
        </figure>`;
};
const allKeys=new Set();
for(const g of groups){
 const title=escape(g.title)+'｜產業解決方案｜崇瀚動能 CHONEX POWER';
 const desc=escape(g.copy);
 const href=url(g),absolute=origin+href;
 let header=top.replace(/<title>.*?<\/title>/,'<title>'+title+'</title>')
   .replace(/(<meta (?:name="description"|property="og:description") content=")[^"]+"/g,'$1'+desc+'"')
   .replace(/(<meta property="og:title" content=")[^"]+"/,'$1'+title+'"')
   .replace(/(<meta property="og:image" content=")[^"]+"/,'$1'+origin+src(g.cover)+'"')
   .replace(/https:\/\/cnxpwr.com\/applications\/"/g,absolute+'"')
   .replace(/<script type="application\/ld\+json">.*?<\/script>/,'<script type="application/ld+json">'+JSON.stringify({'@context':'https://schema.org','@type':'BreadcrumbList',itemListElement:[['首頁','/'],['產業解決方案','/applications/'],[g.title,href]].map(([name,loc],i)=>({'@type':'ListItem',position:i+1,name,item:origin+loc}))})+'</script>');
 assert(header.includes('<header class="site-header"')&&header.includes(css)&&!header.includes('Scenario grid'));
 const tabs=g.groups.length>1?'<nav class="switcher" aria-label="應用分類">'+g.groups.map(([id,name,ids])=>'<a href="#'+id+'">'+escape(name)+' <small>'+ids.split(' ').length+' 張</small></a>').join('')+'</nav>':'';
 const models=g.models.map(m=>'<a href="'+model(m)+'">'+m+' ↗</a>');
 if(g.extra)models.push('<a href="'+more[g.extra]+'">'+g.extra+' ↗</a>');
 const articles=g.groups.map(([id,name,keys,description],idx)=>{
   let ids=keys.split(' ');ids.forEach(k=>{assert(!allKeys.has(k));allKeys.add(k)});
   const layout=ids.length===1?' single':[2,4].includes(ids.length)||ids.includes('T4')?' pairs':'';
   return `<section class="group" id="${id}" aria-labelledby="${id}-title">
      <h2 id="${id}-title">${escape(name)}</h2>
      <p class="summary">${prose(description)}</p>
      <div class="frames${layout}">
        ${ids.map((k,i)=>frame(k,i,idx!==0)).join('\n        ')}
      </div>
    </section>`;
 }).join('\n    ');
 const main=`<main class="album wrap">
  <a class="back" href="/applications/#scene-${g.no}">← 返回產業解決方案</a>
  <div class="lead-row">
    <div><p class="eyebrow">APPLICATION ${g.no}　／　情境示意</p>
    <h1>${escape(g.title)}</h1></div>
    <div class="links">${models.join('')}</div>
  </div>
  ${tabs}
  <div class="panels">
    ${articles}
  </div>
  <p class="context">${prose(g.note)}</p>
  <div class="next"><a href="/applications/#scene-${g.no}">← 其他應用場域</a><a class="primary" href="/contact/">洽詢應用方案 ↗</a></div>
</main>
${lightbox}
`;
 save(href.slice(1)+'index.html',header+main+bottom);
}
assert.equal(allKeys.size,38);
const cards=html.match(cardRE);
for(const m of ['H2-5000','H2-80K','HC-5000','FC-6000']){
 const p=model(m).slice(1)+'index.html';
 const related=cards.filter(block=>block.match(/data-m="(.*?)"/)[1].split(' ').includes(m)).map(block=>{
   const num=block.match(/class="sc-no">(\d+)/)[1],g=groups.find(x=>x.no===num);
   let href=g?url(g):'/applications/#scene-'+num;
   let summary=block.match(/<p>(.*?)<\/p>/)[1],title=block.match(/<h3><a [^>]+>(.*?)<\/a>/)[1];
   if(num==='01'&&m==='H2-80K'){href+='#community';summary='評估以 H2-80K 支援社區供水站、離島漁港和校園防災據點。'}
   if(num==='09'&&m==='FC-6000'){href+='#coast';summary='從海巡接收站到高塔通訊中繼，探索岸際巡航應用。'}
   if(num==='09'&&m==='H2-5000')summary='以移動式電源支援野外維修與零件檢測。';
   if(num==='02')summary='評估 UPS 與氫能機組在電力切換及後續備援的分工。';
   if(num==='04')summary=m==='H2-5000'?'外景攝影、導播工作站及監看設備的分區供電。':'為演唱會舞台周邊的燈光與音響規劃電源。';
   return '<a class="scn" href="'+href+'"><small>'+num+'</small><b>'+title+'</b><span>'+summary+'</span></a>';
 });
 const original=read(p);assert(original.includes('<div class="scns">'));
 save(p,original.replace(/<div class="scns">[\s\S]*?<\/div>/,'<div class="scns">\n        '+related.join('\n        ')+'\n      </div>'));
}
const routes=['/applications/',...groups.map(url),...['H2-5000','H2-80K','HC-5000','FC-6000'].map(model)];
let map=read('sitemap.xml');
for(const route of routes){
 const tag='<loc>'+origin+route+'</loc>';
 if(map.includes(tag))map=map.replace(new RegExp(tag.replaceAll('.','\\.')+'\\s*<lastmod>[^<]+</lastmod>'),tag+'\n    <lastmod>2026-12-20</lastmod>');
 else map=map.replace('</urlset>','  <url>\n    '+tag+'\n    <lastmod>2026-12-20</lastmod>\n  </url>\n</urlset>');
}
save('sitemap.xml',map);
