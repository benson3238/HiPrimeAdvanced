# -*- coding: utf-8 -*-
"""cnxpwr.com 靜態網站產生器（V2.4）。
用法：在專案根目錄執行  python3 _build/build.py
輸出：各語系頁面、404.html、sitemap.xml、robots.txt、assets/。
_build 資料夾以底線開頭，GitHub Pages（Jekyll）不會發布。
"""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *  # noqa

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
E = html.escape
OUT_DIR = {"zh": "", "en": "en", "ja": "jp"}
PAGE_TYPE = {key: "product" if key in PRODUCTS else key for key in PAGES}
FONTS = {
 "zh": "family=Inter:wght@400;600;700&family=Montserrat:wght@700;900&family=Noto+Sans+TC:wght@400;500;700",
 "en": "family=Inter:wght@400;600;700&family=Montserrat:wght@700;900&family=Noto+Sans+TC:wght@400;500;700",
 "ja": "family=Inter:wght@400;600;700&family=Montserrat:wght@700;900&family=Noto+Sans+JP:wght@400;500;700",
}


def url(lang, page):
    return SITE + "/" + LANGS[lang]["prefix"] + SLUG[page]


def rel(lang, page):
    return "/" + LANGS[lang]["prefix"] + SLUG[page]


def logo(lang):
    return (f'<a class="logo brand-identity" href="{rel(lang, "home")}" aria-label="CHONEX POWER | 崇瀚動能">'
            '<span class="brand-word">CHONEX POWER</span><span class="brand-local"> | 崇瀚動能</span></a>')


def head(lang, page):
    p = T[lang]["pages"][page]
    css_version = {'home': '26-home', 'news': '25-news-six', 'about': '27-about-milestones'}.get(page, '25-applications-b')
    theme_color = '#FAFBFD'
    body_class = f"lang-{lang}" + (" about-page" if page == "about" else " home-page" if page == "home" else " applications-page" if page == "applications" else " news-page" if page == "news" else "")
    alt = "".join('<link rel="alternate" hreflang="%s" href="%s">' % (LANGS[l]["hreflang"], url(l, page)) for l in LANGS)
    alt += '<link rel="alternate" hreflang="x-default" href="%s">' % url("zh", page)
    og_alt = "".join('<meta property="og:locale:alternate" content="%s">' % LANGS[l]["og"] for l in LANGS if l != lang)
    return f"""<!DOCTYPE html>
<html lang="{LANGS[lang]['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(p['title'])}</title>
<meta name="description" content="{E(p['desc'])}">
<link rel="canonical" href="{url(lang, page)}">
{alt}
<meta property="og:type" content="website">
<meta property="og:site_name" content="CHONEX POWER | 崇瀚動能">
<meta property="og:title" content="{E(p['title'])}">
<meta property="og:description" content="{E(p['desc'])}">
<meta property="og:url" content="{url(lang, page)}">
<meta property="og:image" content="{SITE}/assets/catalog/{MEDIA.get(page, "x8")}.webp">

<meta property="og:locale" content="{LANGS[lang]['og']}">{og_alt}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{theme_color}">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS[lang]}&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={css_version}">
<script type="application/ld+json">{json.dumps(jsonld(lang, page), ensure_ascii=False)}</script>
</head>
<body class="{body_class}">
<a class="skip" href="#main">{E(T[lang]['skip'])}</a>
"""


def header(lang, page):
    t = T[lang]
    home = rel(lang, "home")
    def navhref(h):
        if page == 'home' and h in ('products', 'technology'):
            return '#' + h
        return home + h if h.startswith("#") else rel(lang, h)
    nav = "".join('<a href="%s">%s</a>' % (navhref(h), E(n)) for n, h in t["nav"])
    langs = "".join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (
        rel(l, page), LANGS[l]["hreflang"], LANGS[l]["html"], ' aria-current="true"' if l == lang else "", E(LANGS[l]["label"])) for l in LANGS)
    cta = '#contact' if page == 'home' else rel(lang, "contact")
    return f"""<header class="site-header">
<div class="wrap hdr">
{logo(lang)}
<nav class="nav" aria-label="{E(t['menu'])}">{nav}</nav>
<div class="hdr-right">
<div class="langs" role="group" aria-label="{E(t['lang_aria'])}">{langs}</div>
<a class="btn btn-primary btn-sm" href="{cta}">{E(t['cta'])}</a>
<details class="mnav"><summary aria-label="{E(t['menu'])}"><span></span><span></span><span></span></summary>
<div class="mnav-panel">{nav}<a href="{cta}">{E(t['cta'])}</a></div></details>
</div>
</div>
</header>
<main id="main">
"""


def footer(lang, page):
    t = T[lang]
    if page == 'home':
        links = [rel(lang,'products') + '#system-' + p['id'] for p in SYNC_CONTENT[lang]['products']]
        links.extend((rel(lang,'rental'), rel(lang,'motor')))
        prods = ''.join(f'<li><a href="{target}">{E(name)}</a></li>' for target, name in zip(links, HOME[lang]['footer']))
        company = ''.join(f'<li><a href="{rel(lang,key)}">{E(name)}</a></li>' for name,key in t['nav'] if key in ('about','applications','news'))
        address = f"崇瀚動能科技股份有限公司｜{E(t['location'])}<br>Email："
    else:
        company = f"""<li><a href="{rel(lang,'about')}">{E(T[lang]['pages']['about']['title'].split('｜')[0].split(' | ')[0])}</a></li>"""
        address = f"崇瀚動能科技股份有限公司｜{E(t['location'])}｜"
        prods = "".join('<li><a href="%s">%s</a></li>' % (rel(lang, p), E(t["products"][p]["name"])) for p in PRODUCTS)
    return f"""</main>
<footer class="site-footer">
<div class="wrap foot">
<div class="foot-brand">{logo(lang)}
<p class="company-info">{address}<a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h2>{E(t['foot_products'])}</h2><ul>{prods}</ul></div>
<div><h2>{E(t['foot_company'])}</h2><ul>
{company}
<li><a href="{rel(lang,'contact')}">{E(t['cta'])}</a></li>
<li><a href="{rel(lang,'privacy')}">{E(t['privacy'])}</a></li>
<li><a href="{LINE_URL}" rel="noopener" target="_blank">{E(t['line'])}</a></li></ul></div>
</div>
<div class="wrap foot-base"><span>© 2026 崇瀚動能科技股份有限公司 {E(t['rights'])}</span><span class="motto">Hydrogen Power. Engineered for the Real World.</span></div>
</footer>
<script src="/assets/site.js?v={'26-home' if page == 'home' else '25-applications-b'}" defer></script>
</body>
</html>
"""


def crumbs(lang, page):
    t = T[lang]
    items = [(t["home_crumb"], rel(lang, "home"))]
    if page in PRODUCTS:
        items.append((t["products_crumb"], rel(lang, "products")))
        items.append((t["products"][page]["name"], None))
    else:
        items.append((T[lang]["pages"][page]["title"].split("｜")[0].split(" | ")[0], None))
    li = "".join(('<li><a href="%s">%s</a></li>' % (h, E(n))) if h else ('<li aria-current="page">%s</li>' % E(n)) for n, h in items)
    return '<nav class="crumbs wrap" aria-label="%s"><ol>%s</ol></nav>' % (E(BREADCRUMB[lang]), li)


def jsonld(lang, page):
    t = T[lang]
    p = t["pages"][page]
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "崇瀚動能科技股份有限公司", "alternateName": "CHONEX POWER",
           "url": SITE + "/", "email": EMAIL,
           "address": {"@type": "PostalAddress", "addressLocality": "Tainan", "addressCountry": "TW"},
           "parentOrganization": {"@type": "Organization", "@id": "https://hipradv.com/#organization",
                                  "name": "上元先進股份有限公司", "url": HIPRADV_URL}}
    webpage = {"@type": "WebPage", "@id": url(lang, page) + "#webpage", "url": url(lang, page), "name": p["title"],
               "description": p["desc"], "inLanguage": LANGS[lang]["hreflang"], "isPartOf": {"@id": SITE + "/#website"}}
    graph = []
    if page == "home":
        graph = [org, {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "CHONEX POWER | 崇瀚動能",
                       "publisher": {"@id": SITE + "/#org"}, "inLanguage": ["zh-TW", "en", "ja"]}, webpage]
    else:
        bc = {"@type": "BreadcrumbList", "itemListElement": []}
        chain = [(t["home_crumb"], url(lang, "home"))]
        if page in PRODUCTS:
            chain.append((t["products_crumb"], url(lang, "products")))
            chain.append((t["products"][page]["name"], url(lang, page)))
        else:
            chain.append((p["title"].split("｜")[0].split(" | ")[0], url(lang, page)))
        for i, (n, u) in enumerate(chain):
            bc["itemListElement"].append({"@type": "ListItem", "position": i + 1, "name": n, "item": u})
        # B2B catalog pages are inquiry-only. Do not claim eligibility for Google's
        # Product rich results without a real, visible offer or customer review.
        # Keep the descriptive WebPage and breadcrumb until eligible product data exists.
        if page in ("microgrid", "rental"):
            graph = [{"@type": "Service", "name": t["products"][page]["name"], "description": p["desc"],
                      "provider": {"@id": SITE + "/#org"}, "serviceType": T["en"]["products"][page]["name"],
                      "url": url(lang, page)}, bc]
        elif page == "about":
            graph = [dict(webpage, **{"@type": "AboutPage"}), org, bc]
        elif page == "contact":
            graph = [dict(webpage, **{"@type": "ContactPage"}), bc]
        else:
            graph = [webpage, bc]
    return {"@context": "https://schema.org", "@graph": graph}


def photo(key,alt,early=False,small=False):
    dual=key in ('generator','charging','x8','expo')
    base='/assets/catalog/'+key
    tiny=base+'-sm.webp'
    src=tiny if dual and small else base+'.webp'
    responsive=f' srcset="{tiny} 768w, {base}.webp 1680w" sizes="(max-width:760px) 100vw, 64vw"' if dual and not small else ''
    priority='fetchpriority="high"' if early else 'loading="lazy"'
    return f'<img src="{src}"{responsive} alt="{E(alt)}" {priority} decoding="async">'


def label(text):
    return '<p class="eyebrow">'+E(text)+'</p>'


def lead(t,english,key,href=''):
    a=f'<a class="more" href="{href}">{E(t["more"])} <span aria-hidden="true">→</span></a>' if href else ''
    return f'<div class="section-head"><div>{label(english)}<h2>{E(t[key])}</h2></div>{a}</div>'


def dl(items, cls='metrics'):
    return f'<dl class="{cls}">'+''.join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k,v in items)+'</dl>'


def inquiry(lang,key,purpose):
    return f'{rel(lang,"contact")}?product={key}&amp;purpose={purpose}'


def ctas(lang,key):
    t=T[lang]
    purpose={'rental':'rental','microgrid':'evaluation'}.get(key,'quote')
    name={'rental':t['rental_cta'],'microgrid':t['project_cta']}.get(key,t['ask_product'])
    a=f'<a class="btn btn-primary" href="{inquiry(lang,key,purpose)}">{E(name)} <span aria-hidden="true">↗</span></a>'
    if key not in ('rental','microgrid'):
        a+=f'<a class="btn btn-ghost" href="{inquiry(lang,key,"datasheet")}">{E(t["purpose"][5])}</a>'
    return '<div class="btns">'+a+'</div>'


def band(lang):
    t=T[lang]
    opts=''.join(f'<a href="{inquiry(lang,key,purpose)}">{E(name)} <span aria-hidden="true">↗</span></a>'
                 for key,purpose,name in zip(('','rental','microgrid','other','other'),PURPOSES,t['purpose']))
    return f'<section id="contact" class="sec band"><div class="wrap duo"><div>{label("CONTACT")}<h2><a href="{rel(lang,"contact")}">{E(t["cta"])}</a></h2><p>{E(t["ask"])}</p></div><div class="directions">{opts}</div></div></section>'


def hero(lang):
    t=T[lang]
    items=['generator','charging','uav-power']
    views,buttons=[],[]
    for i,key in enumerate(items):
        active=i==2
        title=E(t['chooser'][i])
        img=photo(MEDIA[key],t['products'][key]['alt'],active)
        hidden='' if active else ' hidden'
        views.append(f'<figure class="scene {key}" id="slide-{i}"{hidden}>{img}<figcaption><a href="{rel(lang,key)}">{title} <span>↗</span></a><small>{t["illustration"]}</small></figcaption></figure>')
        buttons.append(f'<button type="button" aria-controls="slide-{i}" aria-label="{title}" aria-pressed="{str(active).lower()}">{photo(MEDIA[key],t["products"][key]["alt"],small=True)}</button>')
    title=''.join('<span>'+E(s)+'</span>' for s in t['headline'].split('|'))
    over='CHONEX POWER | 崇瀚動能' if lang=='en' else BRAND
    return f"""<section id="brand-concept" class="hero">
<div class="hero-in">
<div class="hero-copy">{label(over)}<h1>{title}</h1><p class="lead">{E(t['intro'])}</p>
<div class="btns"><a class="btn btn-blue" href="#products">{E(t['explore'])} <span aria-hidden="true">↓</span></a><a class="btn btn-primary" href="{rel(lang,'contact')}">{E(t['cta'])} <span aria-hidden="true">↗</span></a></div></div>
<div class="showcase" aria-live="polite">{''.join(views)}<div class="thumbs" hidden>{''.join(buttons)}</div></div>
</div></section>"""


def cards(lang):
    t=T[lang]
    out=[]
    for i,key in enumerate(PRODUCTS):
        d=t['products'][key]
        cap=t['expo_alt'] if key=='rental' else t['illustration']
        visual=f'<figure>{photo(MEDIA[key],d["alt"],small=True)}<figcaption>{E(cap)}</figcaption></figure>'
        name=E(d['name'])
        en=label(LABEL[key]) if lang!='en' else ''
        tag=['H-3  /  H-20  /  H-80','500 kW · '+t['grid_h'],t['rent_h'][0]+' / '+t['rent_h'][1],t['charge_feature'],' · '.join(MOTORS),'HPU  /  X8  /  VTOL'][i]
        action = {'rental':t['rental_link'], 'microgrid':t['grid_link']}.get(key, t['learn'])
        details=''
        if key=='generator':
            g=t['pages'][key]
            details='<div>'+dl([*g['power'],g['weight']],'mini')+'<small>'+E(t['ac_short'])+'</small></div>'
        out.append(f'<a class="card" href="{rel(lang,key)}">{visual}<div class="card-in">{en}<h3>{name}</h3><p>{E(d["short"])}</p><strong>{E(tag)}</strong>{details}<span class="go">{E(action)} <span>→</span></span></div></a>')
    return '<div class="cards">'+''.join(out)+'</div>'


def application_guide(lang):
    t = T[lang]
    index, articles = [], []
    for slug, scenario in APPLICATIONS.items():
        name, question, assessment, inputs = map(E, scenario[lang])
        products = scenario['products']
        key = products[0]
        purpose = 'rental' if key == 'rental' else 'evaluation'
        index.append(f'<a href="#{slug}">{name} <span aria-hidden="true">↓</span></a>')
        related = ''.join(
            f'<a href="{rel(lang, product)}">{E(t["products"][product]["name"])} <span aria-hidden="true">→</span></a>'
            for product in products)
        articles.append(
            f'<article class="application" id="{slug}" tabindex="-1" aria-labelledby="{slug}-name">\n'
            f'<h2 id="{slug}-name">{name}</h2><h3>{question}</h3>\n'
            f'<p>{assessment}</p><dl><dt>{E(t["app_inputs"])}</dt><dd>{inputs}</dd></dl>\n'
            f'<div class="app-actions"><div>{related}</div>'
            f'<a class="consult" href="{inquiry(lang,key,purpose)}" aria-label="{E(t["app_consult"])} · {name}">'
            f'{E(t["app_consult"])} <span aria-hidden="true">↗</span></a></div>\n</article>')
    return (
        f'<nav class="app-index" id="sectors" aria-label="{E(t["app_index"])}">' + '\n'.join(index) + '</nav>\n'
        '<div class="app-guide">' + '\n'.join(articles) + '</div>\n'
        f'<a class="more" href="#sectors">{E(t["app_top"])} <span aria-hidden="true">↑</span></a>')


def news_media(item, index, lang):
    asset = '/assets/catalog/' + item['filename']
    if os.path.isfile(os.path.join(ROOT, asset.lstrip('/'))):
        visual = f'<img src="{E(asset)}" alt="{E(item["alt"])}" loading="lazy" decoding="async">'
    else:
        filename = f'<small>{E(item["filename"])}</small>' if lang == 'zh' else ''
        visual = (f'<div class="news-placeholder" role="img" aria-label="{E(item["alt"])} · {E(item["placeholder"])}">'
                  f'<span class="news-image-index" aria-hidden="true">{index:02}</span><span>{E(item["placeholder"])}</span>{filename}</div>')
    caption = f'<figcaption>{E(item["caption"])}</figcaption>' if item.get('caption') else ''
    return f'<figure class="news-figure" data-image-path="{E(asset)}"><div class="news-image">{visual}</div>{caption}</figure>'


def news(lang, full=False):
    cards = []
    for index, item in enumerate(NEWS_CONTENT[lang]['items'], 1):
        read = f'<a class="btn btn-primary news-read-more" href="{E(MEDIA_URL)}" target="_blank" rel="noopener">{E(item["button"])}</a>' if item.get('button') else ''
        cards.append(f'''<article class="news-card" id="event-{item['date']}" aria-labelledby="news-title-{item['date']}">
{news_media(item,index,lang)}<div class="news-card-copy"><div class="news-meta"><time datetime="{item['date']}">{item['date'].replace('-', '.')}</time><span class="news-category">{E(item['category'])}</span></div>
<h3 id="news-title-{item['date']}">{E(item['title'])}</h3><p class="news-summary">{E(item['body'])}</p>{read}</div></article>''')
    return '<div class="news-grid">'+''.join(cards)+'</div>'


def news_contact(lang):
    a = NEWS_CONTENT[lang]
    presets = [('', 'quote'), ('rental','rental'), ('microgrid','evaluation'), ('other','oem'), ('other','partner')]
    buttons = ''.join(f'<a class="btn app-contact-link" href="{inquiry(lang, product, purpose)}">{E(label)}</a>' for label,(product,purpose) in zip(a['actions'],presets))
    return f'''<section id="contact" class="suite-section suite-alternate suite-cta news-contact" aria-labelledby="news-contact-title"><div class="wrap app-contact-grid"><div>
<p class="suite-kicker">{E(a['contactLabel'])}</p><h2 id="news-contact-title">{E(a['contactTitle'])}</h2><p>{E(a['contactIntro'])}</p></div>
<div class="app-contact-actions news-contact-actions">{buttons}</div></div></section>'''


def mapped_media(filename, title, index, lang, scenario=False, caption=''):
    asset = '/assets/catalog/' + filename
    frame = 'suite-media' + (' suite-media-scenario' if scenario else '')
    if os.path.isfile(os.path.join(ROOT, asset.lstrip('/'))):
        visual = f'<img src="{E(asset)}" alt="{E(title)}" loading="lazy" decoding="async">'
    else:
        pending = SYNC_CONTENT[lang]['imagePending']
        filename_label = f'<small>{E(filename)}</small>' if lang == 'zh' else ''
        visual = (f'<div class="suite-placeholder" role="img" aria-label="{E(title)} · {E(pending)}">'
                  f'<span class="suite-image-number" aria-hidden="true">{index:02}</span>'
                  f'<span>{E(pending)}</span>{filename_label}</div>')
    if scenario:
        note = f'<figcaption>{E(caption)}</figcaption>' if caption else ''
        return f'<figure class="scenario-figure" data-image-path="{E(asset)}"><div class="{frame}">{visual}</div>{note}</figure>'
    return f'<figure class="{frame}" data-image-path="{E(asset)}">{visual}</figure>'


def suite_products(lang, standalone=False):
    a = SYNC_CONTENT[lang]
    cards = []
    for i, item in enumerate(a['products'], 1):
        points = ''.join('<li>' + E(value) + '</li>' for value in item['highlights'])
        cards.append(f'''<article class="system-card" id="system-{item['id']}" aria-labelledby="system-{item['id']}-title">
{mapped_media(item['filename'], item['model'], i, lang)}<div class="system-copy">
<p class="suite-kicker">SYSTEM {i:02}</p><h4 id="system-{item['id']}-title">{E(item['title'])}</h4>
<p class="system-model"><strong>{E(a['modelLabel'])}</strong>{E(item['model'])}</p>
<p><strong>{E(a['introLabel'])}</strong>{E(item['intro'])}</p>
<h5>{E(a['highlightsLabel'])}</h5><ul class="suite-points">{points}</ul></div></article>''')
    heading = 'h1' if standalone else 'h2'
    return f'''<section id="products" class="suite-section suite-surface" aria-labelledby="products-title"><div class="wrap">
<p class="suite-kicker">01 / PRODUCTS &amp; SOLUTIONS</p><{heading} id="products-title">{E(a['productsTitle'])}</{heading}>
<p class="suite-intro">{E(a['productsIntro'])}</p><h3 class="suite-grid-title">{E(a['systemsTitle'])}</h3>
<div class="system-grid">{''.join(cards)}</div></div></section>'''


def suite_technology(lang, standalone=False):
    a = SYNC_CONTENT[lang]
    cards = []
    for i, item in enumerate(a['technologies'], 1):
        cards.append(f'''<article class="technology-card" id="technology-{item['id']}" aria-labelledby="technology-{item['id']}-title">
<p class="technology-code">{E(item['code'])}</p><h3 id="technology-{item['id']}-title">{E(item['title'])}</h3>
<p class="suite-tag">{E(item['tag'])}</p><p><strong>{E(a['featuresLabel'])}</strong>{E(item['features'])}</p>
<p class="technology-uses"><strong>{E(a['usesLabel'])}</strong>{E(item['uses'])}</p></article>''')
    heading = 'h1' if standalone else 'h2'
    target = rel(lang, 'applications') + '#applications'
    return f'''<section id="technology" class="suite-section suite-alternate" aria-labelledby="technology-title"><div class="wrap">
<p class="suite-kicker">02 / TECHNOLOGY &amp; ENERGY PATHWAYS</p><{heading} id="technology-title">{E(a['technologyTitle'])}</{heading}>
<p class="suite-intro">{E(a['technologyIntro'])}</p><div class="technology-grid">{''.join(cards)}</div>
<a class="btn btn-primary suite-jump" href="{target}">{E(a['applicationsButton'])}</a></div></section>'''


def suite_applications(lang, standalone=False):
    a = APPLICATION_B[lang]
    cards = []
    for i, item in enumerate(a['cards'], 1):
        destination = rel(lang, item['targetPage']) + item['targetAnchor']
        cards.append(f'''<article class="scenario-card" id="scenario-{item['id']}" aria-labelledby="scenario-{item['id']}-title">
{mapped_media(item['filename'], item['title'].removesuffix(' ↗'), i, lang, True, item.get('caption',''))}<div class="scenario-copy">
<span class="suite-scenario-number" aria-hidden="true">{i:02}</span><h4 id="scenario-{item['id']}-title"><a href="{destination}">{E(item['title'])}</a></h4>
<p class="scenario-value">{E(item['subtitle'])}</p><p class="scenario-equipment">{E(item['equipment'])}</p></div></article>''')
    heading = 'h1' if standalone else 'h2'
    return f'''<section id="applications" class="suite-section suite-surface" aria-labelledby="applications-title"><div class="wrap">
<p class="suite-kicker">{E(a['label'])}</p><{heading} id="applications-title">{E(a['title'])}</{heading}>
<p class="suite-intro">{E(a['intro'])}</p><h3 class="suite-grid-title">{E(SYNC_CONTENT[lang]['applicationsWallTitle'])}</h3>
<div class="scenario-grid">{''.join(cards)}</div></div></section>'''


def application_contact(lang):
    a = APPLICATION_B[lang]
    presets = [('', 'quote'), ('rental','rental'), ('microgrid','evaluation'), ('other','oem'), ('other','partner')]
    buttons = ''.join(f'<a class="btn app-contact-link" href="{inquiry(lang, product, purpose)}">{E(label)}</a>' for label,(product,purpose) in zip(a['actions'],presets))
    return f'''<section id="contact" class="suite-section suite-alternate suite-cta applications-contact" aria-labelledby="application-contact-title"><div class="wrap app-contact-grid"><div>
<p class="suite-kicker">{E(a['contactLabel'])}</p><h2 id="application-contact-title">{E(a['contactTitle'])}</h2><p>{E(a['contactIntro'])}</p></div>
<div class="app-contact-actions">{buttons}</div></div></section>'''


def suite_cta(lang, alternate=True):
    a = SYNC_CONTENT[lang]
    surface = 'suite-alternate' if alternate else 'suite-surface'
    return f'''<section id="contact" class="suite-section {surface} suite-cta" aria-labelledby="suite-cta-title"><div class="wrap suite-cta-grid"><div>
<p class="suite-kicker">LET’S ENGINEER WHAT’S NEXT.</p><h2 id="suite-cta-title">{E(a['ctaTitle'])}</h2><p>{E(a['ctaBody'])}</p></div>
<a class="btn btn-primary" href="{inquiry(lang, 'other', 'evaluation')}">{E(a['ctaButton'])}<span aria-hidden="true">↗</span></a></div></section>'''


def suite_entries(lang):
    labels = {'zh': ('探索產品、技術與應用', '查看完整內容'), 'en': ('Explore products, technology and applications', 'Explore'), 'ja': ('製品・技術・用途を見る', '詳しく見る')}[lang]
    cards = []
    for i, key in enumerate(('products','technology','applications'), 1):
        title = T[lang]['pages'][key]['title'].split('｜')[0].split(' | ')[0]
        description = T[lang]['pages'][key]['desc'] if key != 'applications' else SYNC_CONTENT[lang]['applicationsWallTitle']
        cards.append(f'<a class="suite-entry" href="{rel(lang,key)}"><span class="suite-kicker">0{i}</span><h3>{E(title)}</h3><p>{E(description)}</p><span class="more">{E(labels[1])} →</span></a>')
    return f'<section id="solutions" class="suite-section suite-surface"><div class="wrap"><h2>{E(labels[0])}</h2><div class="suite-entry-grid">{"".join(cards)}</div></div></section>'


def page_overview(lang, page):
    body = suite_products(lang, True) if page == 'products' else suite_technology(lang, True)
    return f'{crumbs(lang,page)}<div class="power-suite">{body}{suite_cta(lang, page != "technology")}</div>'


def home_graphic(key):
    return (f'<svg class="home-drawing" viewBox="0 0 800 440" aria-hidden="true" focusable="false">'
            f'<use href="#drawing-{key}"/></svg>')


def home_media(key, filename, alt, preview=False, caption=''):
    path = '/assets/catalog/' + filename
    available = os.path.isfile(os.path.join(ROOT, path.lstrip('/')))
    # The current rental photograph is the site's original Energy Taiwan venue photo.
    src = path if available else '/assets/catalog/expo.webp' if key == 'rental' else None
    if src:
        loading = 'eager' if preview and key == 'fc-6000' else 'lazy'
        visual = f'<img src="{E(src)}" alt="{E(alt)}" loading="{loading}" decoding="async">'
    else:
        visual = home_graphic(key) + f'<small class="home-filename">{E(filename)}</small>'
    attrs = f' id="preview-{key}"' if preview else ''
    if preview and key != 'fc-6000':
        attrs += ' hidden'
    note = f'<figcaption>{E(caption)}</figcaption>' if caption else ''
    return f'''<figure class="home-figure" data-image-path="{E(path)}"{attrs}>
<div class="home-visual">{visual}</div>{note}</figure>'''


def home_hero(lang):
    data = HOME[lang]
    photos, choices = [], []
    for i, product in enumerate(SYNC_CONTENT[lang]['products']):
        key = product['id']
        photos.append(home_media(key, product['filename'], product['model'], preview=True))
        name, detail = data['preview'][i]
        choices.append(f'''<button type="button" aria-controls="preview-{key}" aria-pressed="{str(i == 0).lower()}">
{home_graphic(key)}<span><strong>{E(name)}</strong><span>{E(detail)}</span></span></button>''')
    heading = ''.join(f'<span>{E(s)}</span>' for s in data['heading'])
    return f'''<section id="brand-concept" class="home-hero" aria-labelledby="home-title">
<div class="wrap">
<div class="home-stage">
<div class="home-message">
<p class="home-label" lang="en">{BRAND}</p>
<h1 id="home-title">{heading}</h1>
<p class="home-lead">{E(data['intro'])}</p>
<div class="btns">
<a class="btn btn-primary" href="#products">{E(data['buttons'][0])}</a>
<a class="btn btn-ghost" href="#contact">{E(data['buttons'][1])}</a>
</div>
</div>
<div class="home-showcase" aria-live="polite">{''.join(photos)}</div>
</div>
<div class="home-picker" role="group" aria-label="{E(data['select'])}">{''.join(choices)}</div>
</div></section>'''


def home_services(lang):
    data = HOME[lang]
    event = NEWS_CONTENT[lang]['items'][2]
    services = []
    for key, label, filename in [('rental', 'Hydrogen Power Rental', event['filename']),
                                 ('motor', 'UAV Brushless Motors', '無刷馬達組裝情境.jpg')]:
        title, intro, *links = data[key]
        tags = links[0] if key == 'rental' else ' · '.join(MOTORS)
        caption = event['caption'] if key == 'rental' else ''
        services.append(f'''<article class="home-service" id="service-{key}">
{home_media(key, filename, event['alt'] if key == 'rental' else title, caption=caption)}
<div class="home-service-body">
<p class="home-label" lang="en">{label}</p><h4>{E(title)}</h4>
<p>{E(intro)}</p><p class="home-tags">{E(tags)}</p>
<a class="more" href="{rel(lang,key)}">{E(links[-1])}</a>
</div></article>''')
    return f'''<h3 class="home-subtitle">{E(data['servicesTitle'])}</h3>
<div class="home-services">{''.join(services)}</div>'''


def home_products(lang):
    data, suite = HOME[lang], SYNC_CONTENT[lang]
    cards = []
    for i, item in enumerate(suite['products']):
        key, model = item['id'], item['model']
        large = key == 'h2-80k'
        intro = data['largeIntro'] if large else item['intro']
        points = ''.join(f'<li>{E(point)}</li>' for point in item['highlights'])
        cards.append(f'''<article class="system-card" id="system-{key}" aria-labelledby="system-{key}-title">
{home_media(key, item['filename'], model)}
<div class="system-copy">
<h3 id="system-{key}-title">{E(item['title'])}</h3>
<p class="system-model">{E(model)}</p>
<p>{E(intro)}</p>
<h4>{E(suite['highlightsLabel'])}</h4><ul class="suite-points">{points}</ul>
<a class="more" href="{rel(lang,'products')}#system-{key}" aria-label="{E(model)} · {E(data['details'][int(large)])}">{E(data['details'][int(large)])}</a>
</div></article>''')
    return f'''<section id="products" class="home-section suite-alternate" aria-labelledby="products-title">
<div class="wrap">
<p class="home-label" lang="en">PRODUCTS &amp; SOLUTIONS</p>
<h2 id="products-title">{E(suite['systemsTitle'])}</h2>
<p class="home-lead">{E(data['productsIntro'])}</p>
<div class="system-grid">{''.join(cards)}</div>
{home_services(lang)}
</div></section>'''


def home_technology(lang):
    data, suite = HOME[lang], SYNC_CONTENT[lang]
    icons = (
        'M13 4 4 24h13l-3 13 20-23H21l5-10Z',
        'M3 11 20 3l17 8-17 8ZM3 20l17 8 17-8M3 29l17 8 17-8',
        'M4 11h6q4 0 7 5l6 9q2 4 7 4h6m-6-6 6 6-6 6M4 29h6q4 0 7-5l6-9q2-4 7-4h6m-6-6 6 6-6 6',
        'M20 13v7m-5 3-6 4m16-4 6 4M20 13a5 5 0 1 1 0-10 5 5 0 0 1 0 10ZM7 36a5 5 0 1 1 0-10 5 5 0 0 1 0 10Zm26 0a5 5 0 1 1 0-10 5 5 0 0 1 0 10ZM20 29a5 5 0 1 1 0-10 5 5 0 0 1 0 10Z',
    )
    cards = []
    for i, item in enumerate(suite['technologies']):
        features, uses = data['technology'][i] if 'technology' in data else (item['features'], item['uses'])
        key = item['id']
        cards.append(f'''<article class="technology-card" id="technology-{key}">
<svg class="home-symbol" viewBox="0 0 40 40" aria-hidden="true"><path d="{icons[i]}"/></svg>
<h3><a href="{rel(lang,'technology')}#technology-{key}">{E(item['title'])}</a></h3>
<p class="suite-tag">{E(item['tag'])}</p>
<p>{E(features)}</p>
<p class="technology-uses"><strong>{E(suite['usesLabel'])}</strong>{E(uses)}</p>
</article>''')
    return f'''<section id="technology" class="home-section suite-surface" aria-labelledby="technology-title">
<div class="wrap">
<p class="home-label" lang="en">CORE TECHNOLOGIES</p>
<h2 id="technology-title">{E(suite['technologyTitle'])}</h2>
<p class="home-lead">{E(data['technologyIntro'])}</p>
<div class="technology-grid">{''.join(cards)}</div>
<a class="btn btn-primary suite-jump" href="{rel(lang,'applications')}">{E(data['applications'])}</a>
</div></section>'''


def page_home(lang):
    data = HOME[lang]
    with open(os.path.join(ROOT, '_build', 'home-graphics.svg'), encoding='utf-8') as src:
        graphics = src.read()
    presets = [('', 'quote'), ('rental','rental'), ('microgrid','evaluation'), ('other','oem'), ('other','partner')]
    buttons = ''.join(f'<a class="btn app-contact-link" href="{inquiry(lang, product, purpose)}">{E(label)}</a>'
                      for label,(product,purpose) in zip(NEWS_CONTENT[lang]['actions'], presets))
    return f'''{graphics}
{home_hero(lang)}
{home_products(lang)}
{home_technology(lang)}
<section id="manufacturing" class="home-section suite-alternate" aria-labelledby="manufacturing-title">
<div class="wrap home-made">
<div><p class="home-label">{E(data['made'])}</p>
<h2 id="manufacturing-title">{E(data['manufacturing'])}</h2>
<p class="home-lead">{E(data['experience'])}</p>
<div class="btns"><a class="btn btn-primary" href="{rel(lang,'about')}">{E(data['about'])}</a>
<a class="btn btn-ghost" href="{HIPRADV_URL}" target="_blank" rel="noopener">{E(data['parent'])}</a></div></div>
{home_graphic('flange')}
</div></section>
<section id="contact" class="home-section suite-surface" aria-labelledby="home-contact-title">
<div class="wrap"><p class="home-label" lang="en">CONTACT</p>
<h2 id="home-contact-title">{E(data['contact'])}</h2>
<p class="home-lead">{E(data['consult'])}</p>
<div class="home-actions">{buttons}</div></div></section>'''


def page_listing(lang, page):
    if page == 'applications':
        return f'{crumbs(lang,page)}<div class="power-suite">{suite_applications(lang, True)}{application_contact(lang)}</div>'
    a = NEWS_CONTENT[lang]
    return f'''{crumbs(lang,page)}<div class="news-page-content"><section class="suite-section suite-surface news-section" aria-labelledby="news-page-title"><div class="wrap">
<p class="suite-kicker">{E(a['label'])}</p><h1 id="news-page-title">{E(a['title'])}</h1><p class="suite-intro">{E(a['intro'])}</p>{news(lang,True)}</div></section>{news_contact(lang)}</div>'''


def about_photo(index, frame=''):
    """Use only the explicitly mapped photograph; missing originals remain labelled placeholders."""
    image = ABOUT_ZH['images'][index]
    asset = '/assets/catalog/' + image['filename']
    media_class = 'cx-media' + (' cx-media-' + frame if frame else '')
    if os.path.isfile(os.path.join(ROOT, asset.lstrip('/'))):
        media = (f'<div class="{media_class}"><img src="{E(asset)}" alt="{E(image["alt"])}" '
                 'loading="lazy" decoding="async"></div>')
    else:
        media = (f'<div class="{media_class}" role="img" aria-label="{E(image["alt"])}（圖片預留）" '
                 f'data-image-path="{E(asset)}"><div class="cx-placeholder">'
                 f'<span class="cx-placeholder-index" aria-hidden="true">{image["index"]}</span>'
                 f'<strong>{E(image["label"])}</strong><small>{E(image["filename"])}</small></div></div>')
    return f'<figure>{media}<figcaption>{E(image["caption"])}</figcaption></figure>'


def about_photo_i18n(lang, index, frame=''):
    """en/ja version of about_photo: same mapped file, localized text; placeholders follow news_media."""
    image = ABOUT_ZH['images'][index]
    m = ABOUT_MILESTONES[lang]
    loc = m['images'][index]
    asset = '/assets/catalog/' + image['filename']
    media_class = 'cx-media' + (' cx-media-' + frame if frame else '')
    if os.path.isfile(os.path.join(ROOT, asset.lstrip('/'))):
        media = (f'<div class="{media_class}"><img src="{E(asset)}" alt="{E(loc["alt"])}" '
                 'loading="lazy" decoding="async"></div>')
    else:
        media = (f'<div class="{media_class}" role="img" aria-label="{E(loc["alt"])} · {E(m["placeholder"])}" '
                 f'data-image-path="{E(asset)}"><div class="cx-placeholder">'
                 f'<span class="cx-placeholder-index" aria-hidden="true">{image["index"]}</span>'
                 f'<strong>{E(loc["label"])}</strong><small>{E(m["placeholder"])}</small></div></div>')
    return f'<figure>{media}<figcaption>{E(loc["caption"])}</figcaption></figure>'


def about_milestones(lang):
    """en/ja milestones section, mirroring the zh About markup so it shares the .cx-about styles."""
    m = ABOUT_MILESTONES[lang]
    def model(item):
        return '<p class="cx-model"><strong>' + E(m['model_label']) + '</strong>' + E(item['model']) + '</p>'
    def story(item):
        return ('<p class="cx-milestone-copy"><span class="cx-story-label">' + E(m['story_label']) + '</span>'
                + E(item['story']) + '</p>')
    pair = ''.join('<div>' + about_photo_i18n(lang, i + 1, 'square') + '<p class="cx-product-note"><strong>'
                   + E(f['title']) + '</strong>' + E(f['body']) + '</p></div>'
                   for i, f in enumerate(m['second']['features']))
    read = (f'<p><a class="cx-inline-link" href="{E(MEDIA_URL)}" target="_blank" rel="noopener">'
            f'{E(m["read"])} <span aria-hidden="true">↗</span></a></p>')
    return f"""<div class="cx-about">
<section class="cx-section cx-milestones" id="milestones" aria-labelledby="milestones-title"><div class="cx-wrap">
<p class="cx-eyebrow">{E(m['eyebrow'])}</p><h2 class="cx-section-title" id="milestones-title">{E(m['title'])}</h2><p class="cx-section-intro">{E(m['intro'])}</p>
<article class="cx-milestone" id="generation-1" aria-labelledby="generation-1-title">
<p class="cx-milestone-label"><span class="cx-step" aria-hidden="true">01</span>{E(m['first']['label'])}</p>
<div class="cx-milestone-split">{about_photo_i18n(lang, 0)}<div><h3 class="cx-milestone-title" id="generation-1-title">{E(m['first']['title'])}</h3>{model(m['first'])}{story(m['first'])}{read}</div></div></article>
<article class="cx-milestone" id="generation-2" aria-labelledby="generation-2-title">
<p class="cx-milestone-label"><span class="cx-step" aria-hidden="true">02</span>{E(m['second']['label'])}</p>
<div class="cx-generation-intro"><div><h3 class="cx-milestone-title" id="generation-2-title">{E(m['second']['title'])}</h3>{model(m['second'])}</div>{story(m['second'])}</div>
<div class="cx-product-pair">{pair}</div></article>
<article class="cx-milestone" id="mobile-charging" aria-labelledby="charging-title">
<p class="cx-milestone-label"><span class="cx-step" aria-hidden="true">03</span>{E(m['charging']['label'])}</p>
<div class="cx-milestone-split"><div><h3 class="cx-milestone-title" id="charging-title">{E(m['charging']['title'])}</h3>{model(m['charging'])}{story(m['charging'])}</div>{about_photo_i18n(lang, 3, 'portrait')}</div></article></div></section>
</div>"""


def page_about_zh():
    a = ABOUT_ZH
    m = a['milestones']
    def model(item):
        return '<p class="cx-model"><strong>代表機型：</strong>' + E(item['model']) + '</p>'
    def story(item):
        return '<p class="cx-milestone-copy"><span class="cx-story-label">里程碑故事：</span>' + E(item['story']) + '</p>'
    paragraphs = ''.join('<p' + (' class="cx-story-closing"' if i == 3 else '') + '>' + E(p) + '</p>'
                         for i, p in enumerate(a['story']['paragraphs']))
    pair = ''.join('<div>' + about_photo(i + 1, 'square') + '<p class="cx-product-note"><strong>'
                   + E(f['title']) + '</strong>' + E(f['body']) + '</p></div>'
                   for i, f in enumerate(m['second']['features']))
    value_labels = ('PRECISION', 'EVOLUTION', 'ECOSYSTEM')
    values = ''.join(f'<li><span class="cx-value-index" aria-hidden="true">0{i+1} / {value_labels[i]}</span>'
                     f'<h3>{E(v["title"])}</h3><p>{E(v["body"])}</p></li>'
                     for i, v in enumerate(a['values']['items']))
    return f"""{crumbs('zh', 'about')}
<div class="cx-about">
<section class="cx-hero" aria-labelledby="page-title"><div class="cx-wrap cx-hero-grid"><div>
<p class="cx-eyebrow">ABOUT CHONEX / 關於崇瀚動能</p>
<h1 class="cx-page-title" id="page-title">{E(a['title'])}</h1>
<h2 class="cx-hero-heading">{E(a['hero']['heading'])}<br><span>{E(a['hero']['accent'])}</span></h2>
<p class="cx-hero-intro">{E(a['hero']['intro'])}</p>
<a class="cx-hero-link" href="#milestones">探索研發演進 <span aria-hidden="true">↓</span></a></div>
<div class="cx-hydrogen" aria-hidden="true"><span class="cx-hydrogen-symbol">H<sub>2</sub></span><span class="cx-hydrogen-label">HYDROGEN / ENERGY</span></div></div>
<div class="cx-wrap cx-hero-index" aria-hidden="true"><div><span>01 / PRECISION</span>精密製造底蘊</div><div><span>02 / INTEGRATION</span>氫能系統整合</div><div><span>03 / APPLICATION</span>全場景潔淨動力</div></div></section>
<section class="cx-section cx-story" id="story" aria-labelledby="story-title"><div class="cx-wrap">
<p class="cx-eyebrow">01 / OUR ORIGIN</p><h2 class="cx-section-title" id="story-title">{E(a['story']['title'])}</h2>
<div class="cx-story-layout"><aside class="cx-craft" aria-label="十六年精密製造底蘊"><p class="cx-craft-number">16<span>年</span></p><p class="cx-craft-caption">從微米級工藝，走向潔淨動力。<small>PRECISION MEETS HYDROGEN.</small></p></aside>
<div class="cx-body-copy">{paragraphs}<p><a class="cx-inline-link" href="{HIPRADV_URL}" target="_blank" rel="noopener">認識母公司上元先進 <span aria-hidden="true">↗</span></a></p></div></div></div></section>
<section class="cx-section cx-milestones" id="milestones" aria-labelledby="milestones-title"><div class="cx-wrap">
<p class="cx-eyebrow">02 / ENGINEERING EVOLUTION</p><h2 class="cx-section-title" id="milestones-title">{E(m['title'])}</h2><p class="cx-section-intro">{E(m['intro'])}</p>
<article class="cx-milestone" id="generation-1" aria-labelledby="generation-1-title">
<p class="cx-milestone-label"><span class="cx-step" aria-hidden="true">01</span>GENERATION 01 / 第一代破局</p>
<div class="cx-milestone-split">{about_photo(0)}<div><h3 class="cx-milestone-title" id="generation-1-title">{E(m['first']['title'])}</h3>{model(m['first'])}{story(m['first'])}<p><a class="cx-inline-link" href="{E(MEDIA_URL)}" target="_blank" rel="noopener">閱讀工商時報報導 <span aria-hidden="true">↗</span></a></p></div></div></article>
<article class="cx-milestone" id="generation-2" aria-labelledby="generation-2-title">
<p class="cx-milestone-label"><span class="cx-step" aria-hidden="true">02</span>GENERATION 02 / 第二代進化</p>
<div class="cx-generation-intro"><div><h3 class="cx-milestone-title" id="generation-2-title">{E(m['second']['title'])}</h3>{model(m['second'])}</div>{story(m['second'])}</div>
<div class="cx-product-pair">{pair}</div></article>
<article class="cx-milestone" id="mobile-charging" aria-labelledby="charging-title">
<p class="cx-milestone-label"><span class="cx-step" aria-hidden="true">03</span>2026.11 / 移動式能源補給</p>
<div class="cx-milestone-split"><div><h3 class="cx-milestone-title" id="charging-title">{E(m['charging']['title'])}</h3>{model(m['charging'])}{story(m['charging'])}</div>{about_photo(3, 'portrait')}</div></article></div></section>
<section class="cx-section cx-values" id="values" aria-labelledby="values-title"><div class="cx-wrap">
<p class="cx-eyebrow">03 / WHAT DRIVES US</p><h2 class="cx-section-title" id="values-title">{E(a['values']['title'])}</h2>
<ol class="cx-value-list" role="list">{values}</ol><p class="cx-ecosystem" aria-hidden="true"><span>發電</span><span>→</span><span>儲能</span><span>→</span><span>補能</span><span>→</span><span>飛行</span></p></div></section>
<section class="cx-contact" id="contact" aria-labelledby="contact-title"><div class="cx-wrap cx-contact-grid"><div>
<p class="cx-eyebrow">LET’S ENGINEER WHAT’S NEXT.</p><h2 class="cx-section-title" id="contact-title">{E(a['contact']['title'])}</h2><p>{E(a['contact']['body'])}</p></div>
<a class="cx-button" href="{rel('zh', 'contact')}">{E(a['contact']['cta'])} <span class="cx-arrow" aria-hidden="true">↗</span></a></div></section>
</div>"""


def page_about(lang):
    if lang == "zh":
        return page_about_zh()
    t=T[lang]
    story=t['story']
    title=''.join(t['headline'].split('|'))
    return f"""{crumbs(lang,'about')}<section class="sec wrap story">
{label('CHONEX  /  TAINAN, TAIWAN')}<h1>{E(t['story_h'])}</h1>
<div class="duo"><div>{''.join('<p>'+E(s)+'</p>' for s in story[:3])}</div>
<div class="years"><strong>16</strong><span>{E(t['years'])}</span></div></div>
<div class="duo"><figure>{photo(MEDIA['about'],t['platforms'][3],True)}<figcaption>{E(t['illustration'])} · {E(t['platforms'][3])}</figcaption></figure>
<div>{label('ENGINEERING')}<h2>{E(t['manufacturing'])}</h2>{''.join('<p>'+E(s)+'</p>' for s in story[3:6])}</div></div>
<div class="manifesto"><a href="{HIPRADV_URL}" rel="noopener" target="_blank">{E(story[6])} ↗</a><br>{E(story[7])}<p>{E(title)}</p></div>
</section>{about_milestones(lang)}{band(lang)}"""


def block(heading,body,cl=''):
    return f'<section class="block{cl}"><h2>{E(heading)}</h2>{body}</section>'


def lines(items,ordered=False):
    tag='ol' if ordered else 'ul'
    return '<'+tag+' class="lines">'+''.join('<li>'+E(s)+'</li>' for s in items)+'</'+tag+'>'


def paired(names,descs):
    return '<div class="paired">'+''.join(f'<article><h3>{E(n)}</h3><p>{E(d)}</p></article>' for n,d in zip(names,descs))+'</div>'


def generator(t):
    g=t['pages']['generator']
    specs=[g['model'],(t['method'],t['pem']),*g['power'],*g['ac'],g['weight']]
    tbl='<table><tbody>'+''.join(f'<tr><th scope="row">{E(k)}</th><td>{E(v)}</td></tr>' for k,v in specs)+'</tbody></table>'
    first=block('H-3 · '+t['gen_types'][0],'<p>'+E(t['gen_use'][0])+'</p>'+dl(g['power'])+tbl+f'<p class="notice">{E(g["runtime"])} {E(t["limit"])}</p><p class="small">{E(g["spec_pending"])}</p>',' spec')
    return first+block('H-20 / H-80',paired([m+' · '+s for m,s in zip(('H-20','H-80'),t['gen_types'][1:])],t['gen_use'][1:])+f'<p class="notice">{E(t["gen_pending"])}</p>')


def microgrid(t):
    return block(t['grid_h'],f'<strong class="big">500 kW</strong><p class="notice">{E(t["grid_note"])}</p><p>{E(t["grid_use"])}</p>')+block(t['parts_h'],lines(t['parts']))


def rental(t):
    return block(t['names'][2],paired(t['rent_h'],t['rent']))+block(t['process'],lines(t['steps'],True)+f'<p class="notice">{E(t["rent_quote"])}</p>')


def charging(t):
    return block(t['apps_h'],lines(t['charges']))+block(t['parts_h'],lines(t['flow'],True)+f'<p class="notice">{E(t["charge_note"])}</p>')


def motor(t):
    grid='<div class="motors">'+''.join(f'<article><h3>{k}</h3><p>{E(v)}</p></article>' for k,v in zip(MOTORS,t['motor_use']))+'</div>'
    return block(t['selection'],grid+f'<p>{E(t["motor_request"])}</p>')+block(t['purpose'][5],lines(t['fields'])+f'<p class="notice">{E(t["spec_pending"])}</p>')


def hpu(t):
    out=block(t['hybrid'],f'<p>{E(t["hybrid_p"])}</p><figure>{photo("fixed-wing-uav-hydrogen-cutaway",t["platforms"][2])}<figcaption>{E(t["illustration"])} · {E(t["platforms"][2])}</figcaption></figure>')
    pics=['x8','fixed-wing-uav-flight','uav-fuelcell-detail','hydrogen-powertrain-testbench','uav-cutaway-detail','uav-control-room','uav-field-maintenance']
    entries=list(zip(pics,t['platforms'],t['platform_p']))
    entries.insert(2, ('uav-flight-secondary', t['fixedwing_flight_title'], t['fixedwing_flight_detail']))
    grid='<div class="gallery">'
    for pic,name,detail in entries:
        grid+=f'<article><figure>{photo(pic,name,small=True)}<figcaption>{E(t["illustration"])}</figcaption></figure><h3>{E(name)}</h3><p>{E(detail)}</p></article>'
    return out+block(t['apps_h'],grid+'</div>')+block(t['custom'],f'<p>{E(t["custom_p"])}</p>')


def page_product(lang,page):
    t=T[lang]
    d=t['products'][page]
    intro=t.get({'generator':'gen_intro','charging':'charge_intro','motor':'motor_intro','uav-power':'hpu_intro'}.get(page),d['short'])
    renderers=dict(zip(PRODUCTS,(generator,microgrid,rental,charging,motor,hpu)))
    cap=t['expo_alt'] if page=='rental' else t['illustration']+' · '+d['alt']
    hint=t['export_note'] if page in ('motor','uav-power') else t['h2_note']
    return f"""{crumbs(lang,page)}
<section class="product-top wrap duo">
<div>{label(LABEL[page] if lang!='en' else 'CHONEX POWER | 崇瀚動能')}<h1>{E(d['tagline'] if page=='uav-power' else d['name'])}</h1><p class="promise">{E(d['name'] if page=='uav-power' else d['tagline'])}</p><p class="lead">{E(intro)}</p>{ctas(lang,page)}</div>
<figure>{photo(MEDIA[page],d['alt'],True)}<figcaption>{E(cap)}</figcaption></figure></section>
<div class="alt"><div class="wrap pbody">{renderers[page](t)}
<div class="closing">{ctas(lang,page)}<p class="small">{E(hint)}</p><a href="{rel(lang,'home')}#products">← {E(t['back_products'])}</a></div>
</div></div>"""



def page_contact(lang):
    t = T[lang]; c = t["pages"]["contact"]
    def field(name, label, req, typ="text", auto=""):
        r = ' required' if req else ''
        if req and typ == "text":
            r += r' pattern=".*\S.*"'
        badge = '<span class="req">%s</span>' % E(c["required"]) if req else '<span class="opt">%s</span>' % E(c["optional"])
        return f'<label class="fld"><span>{E(label)} {badge}</span><input type="{typ}" name="{name}"{r}{auto}></label>'
    opts = "".join('<option value="%s">%s</option>' % (pr, E(t["products"][pr]["name"])) for pr in PRODUCTS)
    opts += '<option value="other">%s</option>' % E(c["product_other"])
    purp = "".join('<label class="chk"><input type="checkbox" name="purpose" value="%s"> <span>%s</span></label>' % (k, E(v)) for k, v in c["purposes"].items())
    data = {"email": EMAIL, "subject": c["mail_subject"],
            "labels": {"company": c["f_company"], "country": c["f_country"], "name": c["f_name"], "email": c["f_email"],
                       "product": c["f_product"], "purpose": c["f_purpose"], "message": c["f_message"], "when": c["f_when"],
                       "qty": c["f_qty"], "phone": c["f_phone"]}}
    policy = f'<a href="{rel(lang, "privacy")}">{E(t["privacy"])}</a>'
    return f"""{crumbs(lang, 'contact')}
<section class="phero"><div class="wrap"><h1>{E(c['title'].split('｜')[0].split(' | ')[0])}</h1><p class="lead">{E(c['lead'])}</p></div></section>
<div class="wrap pbody contact">
<form id="inquiry" class="form" method="dialog" data-cfg='{E(json.dumps(data, ensure_ascii=False))}'>
<div class="grid2">
{field('company', c['f_company'], True, auto=' autocomplete="organization"')}
{field('country', c['f_country'], True, auto=' autocomplete="country-name"')}
{field('name', c['f_name'], True, auto=' autocomplete="name"')}
{field('email', c['f_email'], True, 'email', ' autocomplete="email"')}
</div>
<label class="fld"><span>{E(c['f_product'])} <span class="req">{E(c['required'])}</span></span>
<select name="product" required><option value="">{E(c['choose'])}</option>{opts}</select></label>
<fieldset class="fld" aria-describedby="purpose-err"><legend>{E(c['f_purpose'])} <span class="req">{E(c['required'])}</span></legend><div class="chks">{purp}</div>
<p class="err" id="purpose-err" role="alert" hidden>{E(c['err_purpose'])}</p></fieldset>
<label class="fld"><span>{E(c['f_message'])} <span class="opt">{E(c['optional'])}</span></span><textarea name="message" rows="5"></textarea></label>
<div class="grid2">
{field('when', c['f_when'], False)}
{field('qty', c['f_qty'], False)}
{field('phone', c['f_phone'], False, 'tel', ' autocomplete="tel"')}
</div>
<p class="small">{E(c['how'].format(email=EMAIL))}</p>
<p class="small">{E(c['consent']).format(policy=policy)}</p>
<button class="btn btn-primary" type="submit" disabled>{E(c['submit'])}</button>
</form>
<aside class="side"><h2>{E(c['side_h'])}</h2><dl>
<div><dt>{E(c['side_email'])}</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
<div><dt>{E(c['side_line'])}</dt><dd><a href="{LINE_URL}" rel="noopener" target="_blank">LINE ↗</a></dd></div>
<div><dt>{E(c['side_tz'])}</dt><dd>{E(c['side_tz_v'])}</dd></div>
<div><dt>{E(c['side_lang'])}</dt><dd>{E(c['side_lang_v'])}</dd></div>
</dl></aside>
</div>
"""


def page_privacy(lang):
    t = T[lang]; p = t["pages"]["privacy"]
    secs = "".join('<section class="block"><h2>%s</h2><p>%s</p></section>' % (E(h), E(b)) for h, b in p["sections"])
    return f"""{crumbs(lang, 'privacy')}
<section class="phero"><div class="wrap"><h1>{E(p['title'].split('｜')[0].split(' | ')[0])}</h1><p class="small">{E(p['updated'])}</p></div></section>
<div class="wrap pbody narrow">{secs}</div>
"""


def render(lang, page):
    kind = PAGE_TYPE[page]
    body = {"home": lambda: page_home(lang), "product": lambda: page_product(lang, page), "about": lambda: page_about(lang),
            "applications": lambda: page_listing(lang, page), "news": lambda: page_listing(lang, page),
            "products": lambda: page_overview(lang, page), "technology": lambda: page_overview(lang, page),
            "contact": lambda: page_contact(lang), "privacy": lambda: page_privacy(lang)}[kind]()
    if page == "contact":
        body += '<link rel="stylesheet" href="/assets/inquiry-live.css">\n<script type="module" src="/assets/inquiry-live.mjs"></script>\n'
    return head(lang, page) + header(lang, page) + body + footer(lang, page)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def build():
    for name in ("inquiry-core.mjs", "inquiry-ui.mjs", "inquiry-live.mjs", "inquiry-live.css"):
        with open(os.path.join(ROOT, "_build", "inquiry", "frontend", name), encoding="utf-8") as src:
            write("assets/" + name, src.read())
    count = 0
    for lang in LANGS:
        for page in PAGES:
            path = os.path.join(OUT_DIR[lang], SLUG[page], "index.html")
            write(path, render(lang, page)); count += 1
    # sitemap
    urls = []
    for page in PAGES:
        for lang in LANGS:
            alts = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (LANGS[l]["hreflang"], url(l, page)) for l in LANGS)
            alts += '\n    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % url("zh", page)
            urls.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>%s\n  </url>" % (url(lang, page), PAGE_UPDATED.get(page, UPDATED), alts))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)
    # 404 (trilingual)
    write("404.html", f"""<!DOCTYPE html><html lang="zh-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>404｜CHONEX POWER | 崇瀚動能</title><link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="stylesheet" href="/assets/site.css?v=25-applications-b"></head><body><main id="main" class="nf"><div class="wrap">
<p class="eyebrow">404</p>
<h1>{E(NOT_FOUND['zh'][0])}</h1><p><a class="btn btn-primary" href="/">{E(NOT_FOUND['zh'][1])}</a></p>
<h2 lang="en">{E(NOT_FOUND['en'][0])}</h2><p lang="en"><a class="more" href="/en/">{E(NOT_FOUND['en'][1])} →</a></p>
<h2 lang="ja">{E(NOT_FOUND['ja'][0])}</h2><p lang="ja"><a class="more" href="/jp/">{E(NOT_FOUND['ja'][1])} →</a></p>
</div></main></body></html>
""")
    print("built", count, "pages")


if __name__ == "__main__":
    build()
