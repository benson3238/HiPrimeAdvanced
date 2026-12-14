# -*- coding: utf-8 -*-
"""cnxpwr.com 靜態網站產生器（V2.3）。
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
PAGE_TYPE = {"home": "home", "generator": "product", "microgrid": "product", "uav-power": "product",
             "motor": "product", "about": "about", "contact": "contact", "privacy": "privacy"}
PRODUCTS = ["generator", "microgrid", "uav-power", "motor"]
FONTS = {
 "zh": "family=Inter:wght@400;600;700&family=Montserrat:wght@700;900&family=Noto+Sans+TC:wght@400;500;700",
 "en": "family=Inter:wght@400;600;700&family=Montserrat:wght@700;900",
 "ja": "family=Inter:wght@400;600;700&family=Montserrat:wght@700;900&family=Noto+Sans+JP:wght@400;500;700",
}


def url(lang, page):
    return SITE + "/" + LANGS[lang]["prefix"] + SLUG[page]


def rel(lang, page):
    return "/" + LANGS[lang]["prefix"] + SLUG[page]


def logo(lang):
    return ('<a class="logo" href="%s">'
            '<span class="logo-word" role="img" aria-label="CHONEX">CH<span class="o"><span class="o-in"><span class="o-g"></span>'
            '<span class="o-d"></span><span class="o-r"></span></span></span>N<span class="e"><i></i><i></i><i></i></span>'
            '<span class="x">X</span></span>'
            '<span class="logo-sub">POWER SYSTEMS <b>|</b> %s</span></a>') % (rel(lang, "home"), E(T[lang]["brand_sub"]))


ICONS = {
 "generator": '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="14" width="30" height="24" rx="3"/><path d="M36 22h6v8h-6M12 20h18M12 26h18M12 32h10"/><path d="M20 6l-4 8h6l-3 6" class="a"/></svg>',
 "microgrid": '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="5" class="a"/><circle cx="8" cy="10" r="4"/><circle cx="40" cy="10" r="4"/><circle cx="8" cy="38" r="4"/><circle cx="40" cy="38" r="4"/><path d="M11 13l9 8M37 13l-9 8M11 35l9-8M37 35l-9-8"/></svg>',
 "uav-power": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M14 14l20 20M34 14L14 34"/><circle cx="12" cy="12" r="6"/><circle cx="36" cy="12" r="6"/><circle cx="12" cy="36" r="6"/><circle cx="36" cy="36" r="6"/><rect x="19" y="19" width="10" height="10" rx="2" class="a"/></svg>',
 "motor": '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="26" r="16"/><circle cx="24" cy="26" r="9"/><path d="M24 4v13" class="a"/><path d="M14 40l-4 4M34 40l4 4"/></svg>',
}


def head(lang, page):
    p = T[lang]["pages"][page]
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
<meta property="og:site_name" content="崇瀚動能 CHONEX">
<meta property="og:title" content="{E(p['title'])}">
<meta property="og:description" content="{E(p['desc'])}">
<meta property="og:url" content="{url(lang, page)}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{LANGS[lang]['og']}">{og_alt}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121413">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS[lang]}&display=swap">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{json.dumps(jsonld(lang, page), ensure_ascii=False)}</script>
</head>
<body class="lang-{lang}">
<a class="skip" href="#main">{E(T[lang]['skip'])}</a>
"""


def header(lang, page):
    t = T[lang]
    home = rel(lang, "home")
    def navhref(h):
        return home + h if h.startswith("#") else rel(lang, "about")
    nav = "".join('<a href="%s">%s</a>' % (navhref(h), E(n)) for n, h in t["nav"])
    langs = "".join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (
        rel(l, page), LANGS[l]["hreflang"], LANGS[l]["html"], ' aria-current="true"' if l == lang else "", E(LANGS[l]["label"])) for l in LANGS)
    cta = rel(lang, "contact")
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


def footer(lang):
    t = T[lang]
    prods = "".join('<li><a href="%s">%s</a></li>' % (rel(lang, p), E(t["products"][p]["name"])) for p in PRODUCTS)
    return f"""</main>
<footer class="site-footer">
<div class="wrap foot">
<div class="foot-brand">{logo(lang)}
<p>{E(t['company'])}<br>{E(t['location'])}<br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h2>{E(t['foot_products'])}</h2><ul>{prods}</ul></div>
<div><h2>{E(t['foot_company'])}</h2><ul>
<li><a href="{rel(lang,'about')}">{E(T[lang]['pages']['about']['title'].split('｜')[0].split(' | ')[0])}</a></li>
<li><a href="{rel(lang,'contact')}">{E(t['cta'])}</a></li>
<li><a href="{rel(lang,'privacy')}">{E(t['privacy'])}</a></li>
<li><a href="{LINE_URL}" rel="noopener" target="_blank">{E(t['line'])}</a></li></ul></div>
</div>
<div class="wrap foot-base"><span>© 2026 {E(t['company'])}{'　' if lang!='en' else '. '}{E(t['rights'])}</span><span class="motto">Power • People • Progress</span></div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def crumbs(lang, page):
    t = T[lang]
    items = [(t["home_crumb"], rel(lang, "home"))]
    if page in PRODUCTS:
        items.append((t["products_crumb"], rel(lang, "home") + "#products"))
        items.append((t["products"][page]["name"], None))
    else:
        items.append((T[lang]["pages"][page]["title"].split("｜")[0].split(" | ")[0], None))
    li = "".join(('<li><a href="%s">%s</a></li>' % (h, E(n))) if h else ('<li aria-current="page">%s</li>' % E(n)) for n, h in items)
    return '<nav class="crumbs wrap" aria-label="%s"><ol>%s</ol></nav>' % (E(BREADCRUMB[lang]), li)


def jsonld(lang, page):
    t = T[lang]
    p = t["pages"][page]
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "崇瀚動能科技股份有限公司", "alternateName": "CHONEX",
           "url": SITE + "/", "email": EMAIL,
           "address": {"@type": "PostalAddress", "addressLocality": "Tainan", "addressCountry": "TW"}}
    webpage = {"@type": "WebPage", "@id": url(lang, page) + "#webpage", "url": url(lang, page), "name": p["title"],
               "description": p["desc"], "inLanguage": LANGS[lang]["hreflang"], "isPartOf": {"@id": SITE + "/#website"}}
    graph = []
    if page == "home":
        graph = [org, {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "崇瀚動能 CHONEX",
                       "publisher": {"@id": SITE + "/#org"}, "inLanguage": ["zh-TW", "en", "ja"]}, webpage]
    else:
        bc = {"@type": "BreadcrumbList", "itemListElement": []}
        chain = [(t["home_crumb"], url(lang, "home"))]
        if page in PRODUCTS:
            chain.append((t["products_crumb"], url(lang, "home") + "#products"))
            chain.append((t["products"][page]["name"], url(lang, page)))
        else:
            chain.append((p["title"].split("｜")[0].split(" | ")[0], url(lang, page)))
        for i, (n, u) in enumerate(chain):
            bc["itemListElement"].append({"@type": "ListItem", "position": i + 1, "name": n, "item": u})
        if page in ("generator", "uav-power", "motor"):
            graph = [{"@type": "Product", "name": t["products"][page]["name"], "description": p["desc"],
                      "brand": {"@type": "Brand", "name": "CHONEX"}, "manufacturer": {"@id": SITE + "/#org"},
                      "url": url(lang, page)}, bc]
        elif page == "microgrid":
            graph = [{"@type": "Service", "name": t["products"][page]["name"], "description": p["desc"],
                      "provider": {"@id": SITE + "/#org"}, "serviceType": "Hydrogen fuel cell microgrid system integration",
                      "url": url(lang, page)}, bc]
        elif page == "about":
            graph = [dict(webpage, **{"@type": "AboutPage"}), org, bc]
        elif page == "contact":
            graph = [dict(webpage, **{"@type": "ContactPage"}), bc]
        else:
            graph = [webpage, bc]
    return {"@context": "https://schema.org", "@graph": graph}


def lst(items):
    return "<ul class='ticks'>" + "".join("<li>%s</li>" % E(i) for i in items) + "</ul>"


def flow(lang, page):
    t = T[lang]
    d = t["pages"][page]["diagram"]
    if page == "microgrid":
        src, fc, ems, bess, load = d
        body = (f'<div class="mg"><ol class="flow"><li>{E(src)}</li><li>{E(fc)}</li><li class="hl">{E(BUS[lang])}</li><li>{E(load)}</li></ol>'
                f'<div class="mg-sub"><div class="box2"><b>{E(bess)}</b><span>⇅ {E(BUS[lang])}</span></div>'
                f'<div class="box2 dash"><b>{E(ems)}</b><span>{E(EMS_NOTE[lang])}</span></div></div></div>')
    else:
        body = '<ol class="flow">' + "".join('<li%s>%s</li>' % (' class="hl"' if i == 2 else "", E(x)) for i, x in enumerate(d)) + "</ol>"
    return f'<figure class="diagram">{body}<figcaption>{E(t["illustration"])}</figcaption></figure>'


def contact_link(lang, page, purpose="quote"):
    return rel(lang, "contact") + "?product=%s&purpose=%s" % (page, purpose)


# ---------------------------------------------------------------- pages
def page_home(lang):
    t = T[lang]; p = t["pages"]["home"]
    facts = "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (E(a), E(b)) for a, b in p["facts"])
    cards = ""
    for pr in PRODUCTS:
        x = t["products"][pr]
        summary = ""
        if "power" in t["pages"][pr]:
            items = "".join(f"<div><dt>{E(label)}</dt><dd>{E(value)}</dd></div>"
                            for label, value in t["pages"][pr]["power"])
            summary = f'<dl class="power-summary">{items}</dl>'
        cards += f"""<a class="card" href="{rel(lang, pr)}"><span class="ico">{ICONS[pr]}</span>
<span class="tag">{E(x['status'])}</span><h3>{E(x['name'])}</h3><p>{E(x['short'])}</p>{summary}<span class="more">{E(t['learn'])} →</span></a>"""
    rows = "".join('<tr><td class="num">%s</td><th scope="row">%s</th><td>%s</td></tr>' % (E(a), E(b), E(c)) for a, b, c in p["tests"])
    cols = p["tests_cols"]
    apps = "".join('<div class="app"><span class="tag tag-muted">%s</span><h3>%s</h3><p>%s</p></div>' % (E(p["apps_label"]), E(a), E(b)) for a, b in p["apps"])
    news = ""
    for d, h, b, link in p["news"]:
        lk = ('<a class="more" href="%s" rel="noopener" target="_blank">%s ↗</a>' % (link[1], E(link[0]))) if link else ""
        news += '<article class="news"><time datetime="%s">%s</time><h3>%s</h3><p>%s</p>%s</article>' % (d, d, E(h), E(b), lk)
    return f"""<section class="hero"><div class="wrap">
<p class="eyebrow">CHONEX POWER SYSTEMS</p>
<h1><span class="grad">{E(p['h1a'])}</span>{'<wbr>'.join(E(part) for part in p['h1b'])}</h1>
<p class="tagline">{E(p['tagline'])}</p>
<p class="lead">{E(p['intro'])}</p>
<div class="btns"><a class="btn btn-primary" href="#products">{E(p['btn1'])}</a><a class="btn btn-ghost" href="{rel(lang,'contact')}">{E(p['btn2'])}</a></div>
</div></section>
<section id="brand-concept" class="facts-band" aria-label="{E(p['company_h'])}"><dl class="wrap facts">{facts}</dl></section>
<section id="products" class="sec"><div class="wrap">
<h2>{E(p['products_h'])}</h2><p class="sub">{E(p['products_p'])}</p>
<div class="cards">{cards}</div></div></section>
<section id="tests" class="sec sec-alt"><div class="wrap">
<h2>{E(p['tests_h'])}</h2><p class="sub">{E(p['tests_p'])}</p>
<div class="tbl"><table><thead><tr><th scope="col">{E(cols[0])}</th><th scope="col">{E(cols[1])}</th><th scope="col">{E(cols[2])}</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
<section id="applications" class="sec"><div class="wrap">
<h2>{E(p['apps_h'])}</h2><div class="apps">{apps}</div></div></section>
<section id="news" class="sec sec-alt"><div class="wrap">
<h2>{E(p['news_h'])}</h2><div class="newsgrid">{news}</div></div></section>
<section id="company" class="sec"><div class="wrap split">
<div><h2>{E(p['company_h'])}</h2><p>{E(p['company_p'])}</p><a class="more" href="{rel(lang,'about')}">{E(p['company_more'])} →</a></div>
</div></section>
<section id="contact" class="sec cta-band"><div class="wrap split">
<div><h2>{E(p['contact_h'])}</h2><p>{E(p['contact_p'])}</p></div>
<div class="btns"><a class="btn btn-primary" href="{rel(lang,'contact')}">{E(p['contact_btn'])}</a><a class="btn btn-ghost" href="mailto:{EMAIL}">{EMAIL}</a></div>
</div></section>
"""


def page_product(lang, page):
    t = T[lang]; p = t["pages"][page]; x = t["products"][page]
    secs = "".join('<section class="block"><h2>%s</h2>%s</section>' % (E(h), lst(items)) for h, items in p["sections"])
    models = ""
    if page == "motor":
        models = '<section class="block"><h2>%s</h2><ul class="models">%s</ul></section>' % (
            E(p["models_h"]), "".join("<li>%s</li>" % m for m in MOTOR_MODELS))
    diagram = flow(lang, page) if "diagram" in p else ""
    note = ""
    if page in ("uav-power", "motor"):
        note = '<p class="note">%s</p>' % E(t["export_note"])
    if page in ("generator", "microgrid"):
        note = '<p class="note">%s</p>' % E(t["h2_note"])
    purpose = "evaluation" if page == "microgrid" else "quote"
    cta_text = p.get("cta", t["ask_product"])
    spec = ""
    if page != "microgrid":
        table = ""
        if "power" in p:
            rows = "".join(f'<tr><th scope="row">{E(label)}</th><td>{E(value)}</td></tr>'
                           for label, value in p["power"])
            table = (f'<table class="power-spec" aria-label="{E(x["name"])}">'
                     f'<tbody>{rows}</tbody></table>')
        spec = '<section class="block spec"><h2>%s</h2>%s<p>%s</p><a class="more" href="%s">%s →</a></section>' % (
            E(t["spec_pending_title"]), table, E(p.get("spec_pending", t["spec_pending"])),
            contact_link(lang, page, "datasheet"), E(t["pages"]["contact"]["purposes"]["datasheet"]))
    return f"""{crumbs(lang, page)}
<section class="phero"><div class="wrap">
<span class="ico ico-lg">{ICONS[page]}</span>
<h1>{E(x['name'])}</h1>
<p class="tags"><span class="tag">{E(t['status'])}｜{E(x['status'])}</span></p>
<p class="lead">{E(p['lead'])}</p>
<div class="btns"><a class="btn btn-primary" href="{contact_link(lang, page, purpose)}">{E(cta_text)}</a></div>
</div></section>
<div class="wrap pbody">
{diagram}
{models}
{spec}
{secs}
{note}
<div class="cta-inline"><a class="btn btn-primary" href="{contact_link(lang, page, purpose)}">{E(cta_text)}</a>
<a class="more" href="{rel(lang,'home')}#products">← {E(t['back_products'])}</a></div>
</div>
"""


def page_about(lang):
    t = T[lang]; p = t["pages"]["about"]
    rows = "".join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (E(a), ('<a href="mailto:%s">%s</a>' % (b, b)) if b == EMAIL else E(b)) for a, b in p["rows"])
    brand = "".join('<div class="app"><h3>%s</h3><p>%s</p></div>' % (E(a), E(b)) for a, b in p["brand"])
    return f"""{crumbs(lang, 'about')}
<section class="phero"><div class="wrap"><h1>{E(p['title'].split('｜')[0].split(' | ')[0])}</h1></div></section>
<div class="wrap pbody">
<div class="tbl"><table class="kv"><tbody>{rows}</tbody></table></div>
<section class="block"><h2>{E(p['group_h'])}</h2><p>{E(p['group'])}</p><a class="more" href="{HIPRADV_URL}" rel="noopener" target="_blank">{E(p['group_link'])} ↗</a></section>
<section class="block"><h2>{E(p['brand_h'])}</h2><div class="apps apps-2">{brand}</div><p class="motto-line">{E(p['brand_motto'])}</p></section>
<section class="block"><h2>{E(p['intl_h'])}</h2>{lst(p['intl'])}</section>
</div>
"""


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
            "contact": lambda: page_contact(lang), "privacy": lambda: page_privacy(lang)}[kind]()
    if page == "contact":
        body += '<link rel="stylesheet" href="/assets/inquiry-live.css">\n<script type="module" src="/assets/inquiry-live.mjs"></script>\n'
    return head(lang, page) + header(lang, page) + body + footer(lang)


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
            urls.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>%s\n  </url>" % (url(lang, page), UPDATED, alts))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)
    # 404 (trilingual)
    write("404.html", f"""<!DOCTYPE html><html lang="zh-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>404｜崇瀚動能 CHONEX</title><link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="stylesheet" href="/assets/site.css"></head><body><main id="main" class="nf"><div class="wrap">
<p class="eyebrow">404</p>
<h1>{E(NOT_FOUND['zh'][0])}</h1><p><a class="btn btn-primary" href="/">{E(NOT_FOUND['zh'][1])}</a></p>
<h2 lang="en">{E(NOT_FOUND['en'][0])}</h2><p lang="en"><a class="more" href="/en/">{E(NOT_FOUND['en'][1])} →</a></p>
<h2 lang="ja">{E(NOT_FOUND['ja'][0])}</h2><p lang="ja"><a class="more" href="/jp/">{E(NOT_FOUND['ja'][1])} →</a></p>
</div></main></body></html>
""")
    print("built", count, "pages")


if __name__ == "__main__":
    build()
