# -*- coding: utf-8 -*-
"""cnxpwr.com V2.4 驗收檢查（開發方自我檢查與 Claude 驗收共用）。
用法（專案根目錄）：
  python3 _build/build.py          # 先重建
  python3 _build/check_site.py     # 靜態檢查
  python3 _build/check_site.py --browser   # 加做 7 種寬度溢出及三語詢價檢查（需 playwright + chromium）
結果全部 PASS 才可交付驗收。
"""
import glob, json, os, re, sys, subprocess, xml.dom.minidom
from html import unescape
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from content import EMAIL, T, PURPOSES, APPLICATIONS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
BANNED = ["首台", "首創", "零碳", "即將公佈", "UPS", "專利", "Taiwan's first", "Taiwan First", "台湾初", "無人搬送車",
          "Patented", "Seal-less", "シールレス", "特許", "純水", "3 倍", "3倍", "> 3", "THD", "J1939", "防爆",
          "Coming Soon", "近日公開", "service@cnxpwr.com", "cdn.tailwindcss.com", "font-awesome",
          "Tailwind CDN", "Font Awesome", "Civilian & Commercial Use Only", "海外不含氫瓶"]
# 2026-12-17: exact user-supplied About passages only; no site-wide claim exemption.
APPROVED_ABOUT_PASSAGES = ('2026 年 11 '
 '月，崇瀚動能正式發表第一台移動式氫能充電樁，由母公司上元先進精密製造支持、崇瀚動能完成系統整合，將產品版圖從「空中載具」與「獨立發電」延伸至「移動式能源補給基礎設施」。結合可視化雙儲氫瓶監測、大螢幕智慧控管與標準化充電槍介面，無需依賴繁瑣的固定式電網擴容，即可為電動載具、無人機隊與臨時場域提供隨推隨充的高效零碳電力。',
 '當全球淨零碳排與無人載具的浪潮迎面而來，我們看見了傳統電池在「高負載」與「長續航」之間的物理瓶頸，也看見了離網場域對低噪音、零排放備援電力的迫切需求。我們不禁思考：「如果將我們最擅長的輕量化結構加工、精密供氫管路整合，結合零碳排的氫燃料電池，能為產業帶來什麼樣的改變？」',
 '無論是重載氫能無人機專案合作、企業低碳備援電力規劃，或客製化氫能系統整合，歡迎隨時與崇瀚動能工程團隊聯繫，一同開啟零碳動力的新篇章。',
 '從台灣第一台多軸氫能無人機，到全場景移動式氫能供電系統——崇瀚動能，持續定義高效零碳動力的演進極限。',
 '圖／工商時報報導紀錄：台灣首台 4kW 多軸氫能無人機與 3kW 氫能發電機',
 '崇瀚動能首台移動式氫能充電樁（5kW 級距）',
 '崇瀚動能首台移動式氫能充電樁，5kW 級距',
 '首台移動式氫能充電樁（5kW 級距）',
 '全場景零碳生態系：')


# 2026-12-17: exact suite passages explicitly confirmed for publication by the user.
APPROVED_SUITE_PASSAGES = ('崇瀚動能不拘泥於單一發電硬體，而是整合 PEMFC、SOFC、複合式雙軌架構與氨裂解製氫技術，針對不同場域的燃料條件與負載曲線，提供最具經濟效益的零碳動力配置。',
 '串聯發電、儲能與補能最後一哩路，無需申請繁瑣的固定式電網擴容，即可為電動載具、無人機隊與臨時場域提供隨推隨充的高效零碳電力。',
 '歡迎提供您的負載需求與使用環境，由崇瀚動能工程團隊為您免費評估最適合的零碳動力配置。',
 '低溫快速啟動、體積緊湊、零碳排（僅排出水），對負載劇烈變化反應極為靈敏。',
 '極致靜音運轉、零碳排無油煙異味，合規進駐室內與人群場域',
 '快速啟停・高機動零碳')


APPROVED_APPLICATION_B_CONTACT = '請提供使用地點、負載需求與使用期間，由崇瀚動能工程團隊為您免費評估最適合的 PEMFC、SOFC 或複合式零碳動力配置。'


# Only the exact lines supplied in the homepage brief, once per line.
HOME_PASSAGES = (
    '我們不跟電網比一度電多少錢，我們解決的是「沒電可用的那一刻」。崇瀚動能以台灣 16 年精密製造為基礎，整合 PEMFC 與 SOFC 雙燃料電池技術、電力控制與儲供氫架構，提供從 5kW 可攜式發電、6kW 重載無人機，到 80kW～MW 級工業備援的完整零碳動力系統。',
    '極致靜音運轉、零碳排無油煙異味，合規進駐室內與人群場域',
    '串聯發電、儲能與補能最後一哩路，無需申請繁瑣的固定式電網擴容，即可為電動載具、無人機隊與臨時場域提供隨推隨充的高效零碳電力。',
    '依照活動檔期、施工工期與用電需求，提供短期、長期及專案型氫能發電機與移動充電樁租賃服務，讓企業與展演主辦方零門檻導入零碳靜音電力。',
    '崇瀚動能不拘泥於單一發電硬體，而是整合 PEMFC、SOFC、複合式雙軌架構與氨裂解產氫技術，針對不同場域的燃料條件與負載曲線，提供最具經濟效益的零碳動力配置。',
    '快速啟停・高機動零碳',
    '低溫快速啟動、體積緊湊、零碳排（僅排出水），對負載劇烈變化反應靈敏。',
    '請提供使用地點、負載需求、使用期間或感興趣的機型，由崇瀚動能工程團隊為您免費評估最適合的 PEMFC、SOFC 或複合式零碳動力配置。',
)


def claim_check_source(path, source):
    text = unescape(source)
    if path == "about/index.html":
        for passage in APPROVED_ABOUT_PASSAGES:
            reviewed = passage.replace("首台", "").replace("零碳", "")
            text = text.replace(passage, reviewed, 1)
    if path == 'index.html':
        for passage in HOME_PASSAGES:
            text = text.replace(passage, passage.replace('零碳', ''), 1)
    if path in ('products/index.html', 'technology/index.html', 'applications/index.html'):
        for passage in APPROVED_SUITE_PASSAGES:
            text = text.replace(passage, passage.replace('零碳', ''), 1)
    if path == 'applications/index.html':
        text = text.replace(APPROVED_APPLICATION_B_CONTACT, APPROVED_APPLICATION_B_CONTACT.replace('零碳', ''), 1)
    if path == 'news/index.html':
        title = '首台 5kW 移動式氫能充電樁正式發表'
        text = text.replace(title, title.replace('首台', ''), 1)
    return text


WIDTHS = [320, 375, 390, 768, 1024, 1280, 1920]
fails = []


def fail(*a):
    fails.append(" | ".join(str(x) for x in a))


ORIGIN = "https://cnxpwr.com"
PREFIX = {"zh-TW": "", "en": "en/", "ja": "jp/"}
HOME_H1 = {"zh-TW":"從地面到天空，讓氫能成為真正可用的力量。", "en":"Hydrogen power for the ground and the sky.", "ja":"地上から空へ。水素の力を、現場で活きる力に。"}
PRODUCT_PATHS = ("generator/","microgrid/","rental/","charging/","motor/","uav-power/")
PATHS = ("", "products/", "technology/", *PRODUCT_PATHS, "about/", "applications/", "news/", "contact/", "privacy/")
ANCHORS = ["brand-concept", "products", "technology", "manufacturing", "contact"]


COLLABORATION_HEADINGS = {"zh-TW": "國際交流與合作", "en": "International collaboration", "ja": "国際交流と提携"}
COLLABORATION_DATES = ["2026-12", "2026-11", "2026-10", "2026-05-13", "2026-03-12", "2026-02-18"]


NEWS_COLLABORATION_HEADINGS = {"zh-TW": "最新消息與技術實績", "en": "News & technical achievements", "ja": "ニュース・技術実績"}


def check_collaboration(path, source, lang, slug):
    body = source.partition('<main id="main">')[2].partition('</main>')[0]
    if slug != 'news/':
        if any(token in body for token in ('class="updates"','class="news-grid"','class="news-card"','id="event-')):
            fail(path, 'news chronology belongs only on the independent News page')
        return
    headings = [unescape(re.sub(r'<[^>]+>', '', value)).strip() for value in re.findall(r'<h1[^>]*>(.*?)</h1>',body,re.S)]
    if (headings != [NEWS_COLLABORATION_HEADINGS[lang]] or body.count('class="news-grid"') != 1
            or re.findall(r'<time datetime="([^"]+)"', body) != COLLABORATION_DATES
            or re.findall(r'<article class="news-card" id="event-([^"]+)"',body) != COLLABORATION_DATES):
        fail(path, 'News must contain all six complete articles, newest first, exactly once')
    captions = {'zh-TW':'展會紀錄｜2026.10｜台北｜台灣國際智慧能源週會場', 'en':'Exhibition record | 2026.10 | Taipei | Energy Taiwan exhibition venue', 'ja':'展示会記録｜2026.10｜台北｜台湾国際スマートエネルギー展会場'}
    if unescape(body).count(captions[lang]) != 1 or re.findall(r'<figcaption>(.*?)</figcaption>',body,re.S) != [captions[lang]]:
        fail(path, 'exhibition caption must appear exactly once, in one figcaption')


def check_generator_power(path, source, lang, slug):
    # B03, 2026-12-14: check H-3 ratings, simultaneous AC outputs, approximate weight and run time.
    if slug != "generator/":
        # The new homepage presents H2-5000; H-3 remains independently verified on its detail page.
        return
    generator = T[lang.split("-")[0]]["pages"]["generator"]
    labels = [label for label, _ in generator["power"]]
    expected = list(zip(labels, ("2.6 kW", "3.0 kW")))
    model, voltage, frequency = "H-3", "110 V / 220 V", "60 Hz"
    mode, weight, card_wording, depleted = {
        "zh-TW": ("可同時輸出", "約 40 kg", "可同時輸出", "氫氣耗盡"),
        "en": ("Simultaneous", "Approx. 40 kg", "simultaneous", "hydrogen supply is depleted"),
        "ja": ("対応", "約 40 kg", "同時に出力", "水素がなくなるまで"),
    }[lang]
    if not slug:
        card = re.search(r'<a class="card" href="/' + PREFIX[lang] + r'generator/">(.*?)</a>', source, re.S)
        block = card[1] if card else ""
        pairs = re.findall(r"<dt>([^<]+)</dt><dd>([^<]+)</dd>", block)
        expected.append((generator["weight"][0], weight))
        if not all(value in block for value in (model, voltage, frequency, card_wording)):
            fail(path, "missing generator model or simultaneous AC output on card")
    else:
        spec = re.search(r'<section class="block spec">(.*?)</section>', source, re.S)
        block = spec[1] if spec else ""
        pairs = re.findall(r'<th scope="row">([^<]+)</th><td>([^<]+)</td>', block)
        ac = generator["ac"]
        expected = [(generator["model"][0], model), (T[lang.split("-")[0]]["method"],T[lang.split("-")[0]]["pem"]), *expected,
                    (ac[0][0], voltage), (ac[1][0], mode), (ac[2][0], frequency),
                    (generator["weight"][0], weight)]
        runtime = generator.get("runtime", "")
        if (runtime not in unescape(block) or "2.6 kW" not in runtime
                or "3.0 kW" in runtime or depleted not in runtime):
            fail(path, "run time must refer to rated continuous output only")
        if not generator.get("spec_pending") or generator["spec_pending"] not in unescape(block):
            fail(path, "missing generator duration and test conditions notice")
    if len(labels) != 2 or pairs != expected:
        fail(path, "incorrect generator specifications or order", pairs)


def check_localization(path, source):
    lang = "ja" if path.startswith("jp/") else "en" if path.startswith("en/") else "zh-TW"
    slug = path[len(PREFIX[lang]):-len("index.html")]
    if slug not in PATHS or f'<html lang="{lang}">' not in source:
        fail(path, "unexpected page or language")
    expected = {key: "/" + prefix + slug for key, prefix in PREFIX.items()}
    actual = re.findall(r'<a href="([^"]+)" hreflang="([^"]+)"', source)
    if sorted(actual) != sorted((url, code) for code, url in expected.items()):
        fail(path, "language switch must link to the same page")
    expected["x-default"] = expected["zh-TW"]
    alternate = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', source)
    if sorted(alternate) != sorted((key, ORIGIN + url) for key, url in expected.items()):
        fail(path, "wrong hreflang target")
    check_generator_power(path, source, lang, slug)
    check_collaboration(path, source, lang, slug)
    nav = source.partition('<nav class="nav"')[2].partition('</nav>')[0]
    nav_links = re.findall(r'href="([^"]+)"', nav)
    if nav_links[-2:] != ['/' + PREFIX[lang] + 'applications/', '/' + PREFIX[lang] + 'news/']:
        fail(path, "combined News entry must sit immediately after Applications")
    if not slug:
        heading = re.search(r"<h1[^>]*>(.*?)</h1>", source, re.S)
        if not heading or unescape(re.sub(r"<[^>]+>", "", heading[1])) != HOME_H1[lang]:
            fail(path, "homepage H1 changed")
        if re.findall(r'<section id="([^"]+)"', source) != ANCHORS:
            fail(path, "complete suite anchors or section order changed")
        if re.search(r'H-(?:3|20|80)\b|(?:2\.6|3\.0|500)\s*kW|40\s*kg|CHNX|示意圖', source, re.I):
            fail(path, "retired homepage copy")
        if source.count('class="home-service"') != 2 or source.count('class="btn app-contact-link"') != 5:
            fail(path, "homepage services and inquiry presets")
        if source.count('<figcaption>') != 1 or '<figcaption>' not in source.partition('id="service-rental"')[2].partition('</article>')[0]:
            fail(path, 'only the rental event photo has a caption')
        if source.count('aria-controls="preview-') != 4 or source.count('class="system-model"') != 4:
            fail(path, 'four selectable products and four model descriptions')
        if lang == 'zh-TW' and any(unescape(source).count(s) != 1 for s in HOME_PASSAGES):
            fail(path, 'missing or duplicated homepage passages')
        if 'href="#products"' not in source.partition('class="home-message"')[2] or 'href="#contact"' not in source.partition('class="home-message"')[2]:
            fail(path, 'missing hero destinations')
        if f'href="/{PREFIX[lang]}applications/"' not in source.partition('id="technology"')[2].partition('</section>')[0]:
            fail(path, 'homepage technology CTA must lead to applications')
    for start, end in (('<nav class="nav"', '</nav>'), ('<div class="mnav-panel"', '</div>')):
        menu = source.partition(start)[2].partition(end)[0]
        base = '/' + PREFIX[lang]
        destinations = [base+'about/', base+'products/' if slug else '#products',
                        base+'technology/' if slug else '#technology', base+'applications/', base+'news/']
        if 'mnav-panel' in start:
            destinations.append(base+'contact/' if slug else '#contact')
        if re.findall(r'href="([^"]+)"', menu) != destinations:
            fail(path, 'unexpected desktop or mobile navigation', destinations)
    systems = re.findall(r'<article class="system-card" id="system-([^"]+)"', source)
    technologies = re.findall(r'<article class="technology-card" id="technology-([^"]+)"', source)
    scenarios = re.findall(r'<article class="scenario-card" id="scenario-([^"]+)"', source)
    if systems != (['fc-6000','h2-5000','mobile-5kw','h2-80k'] if slug in ('', 'products/') else []):
        fail(path, "four systems required on Home and Products only")
    if technologies != (['pemfc','sofc','hybrid','ammonia'] if slug in ('', 'technology/') else []):
        fail(path, "four pathways required on Home and Technology only")
    expected_scenarios = ['disaster','data-centers','communications','events','inspection','construction','agriculture','cold-chain','defense','ecotourism','research','roadside'] if slug == 'applications/' else []
    if scenarios != expected_scenarios:
        fail(path, "twelve scenarios belong only on Applications")
    if slug == 'technology/' and f'suite-jump" href="/{PREFIX[lang]}applications/#applications"' not in source:
        fail(path, "technology CTA must link to the independent Applications page")
    if slug == "news/" and re.findall(r'<time datetime="(.*?)"',source) != ["2026-12","2026-11","2026-10","2026-05-13","2026-03-12","2026-02-18"]:
        fail(path, "event chronology")
    if slug == "contact/":
        if re.findall(r'<option value="([^"]+)">',source)!=[p[:-1] for p in PRODUCT_PATHS]+["other"]:
            fail(path,"contact product order")
        if re.findall(r'name="purpose" value="([^"]+)"',source) != PURPOSES:
            fail(path,"purpose mismatch")
    if slug=="uav-power/":
        expected_gallery = ["x8-sm", "fixed-wing-uav-flight", "uav-flight-secondary",
                            "uav-fuelcell-detail", "hydrogen-powertrain-testbench",
                            "uav-cutaway-detail", "uav-control-room", "uav-field-maintenance"]
        gallery = source.partition('<div class="gallery">')[2].partition('</div>')[0]
        images = re.findall(r'<img src="/assets/catalog/([^"]+)\.webp"', gallery)
        if images != expected_gallery or "fixed-wing-uav-hydrogen-cutaway.webp" not in source or "x8.webp" not in source:
            fail(path, "HPU image set or order incomplete", images)
        copy = T[lang.split("-")[0]]
        if (gallery.count('<figcaption>' + copy["illustration"] + '</figcaption>') != len(expected_gallery)
                or copy["fixedwing_flight_title"] not in unescape(gallery)
                or copy["fixedwing_flight_detail"] not in unescape(gallery)):
            fail(path, "HPU illustration caption missing or misleading")
    if slug=="generator/" and (re.search(r'\b(?:20|80)\s*kW',source) or 'H-20' not in source or 'H-80' not in source):
        fail(path,"generator model or unverified power")
    if slug=="charging/" and re.search(r'\d\s*kW',source): fail(path,"unverified charging rating")
    if slug in PRODUCT_PATHS:
        key = "h2_note" if slug in PRODUCT_PATHS[:4] else "export_note"
        notice = T[lang.split("-")[0]][key]
        if not notice or notice not in unescape(source):
            fail(path, "missing supply notice")
    # Chinese filenames are literal asset references, even in Japanese previews.
    prose = source.replace('<small class="home-filename">CHONEX_FC-6000_八軸無人機正面.jpeg</small>', '') if not slug else source
    if lang == "ja" and "無人機" in re.sub(r'<[^>]+>', '', prose):
        fail(path, "use ドローン in Japanese")
    if lang == "en" and re.search(r"\bhydrogen\s+generators?\b", source, re.I):
        fail(path, "ambiguous English generator name")
    if not re.search(r'<script type="application/ld\+json">', source):
        fail(path, "missing JSON-LD")
    for tag in re.findall(r"<img\b[^>]*>", source, re.I):
        if not re.search(r'\balt="[^"]+"', tag):
            fail(path, "image missing alt text")


def check_structured_data(path, data, canonical):
    # The four inquiry-only product categories must not emit ineligible Product markup.
    slug = re.sub(r"^(?:en/|jp/)", "", path).removesuffix("index.html")
    if slug not in ("generator/", "uav-power/", "motor/", "charging/"):
        return
    graph = data["@graph"]
    if [node["@type"] for node in graph] != ["WebPage", "BreadcrumbList"]:
        fail(path, "inquiry-only catalog must use WebPage and BreadcrumbList")
        return
    webpage, crumbs = graph
    if webpage["url"] != canonical or webpage["@id"] != canonical + "#webpage":
        fail(path, "incorrect WebPage canonical reference")
    if crumbs["itemListElement"][-1]["item"] != canonical:
        fail(path, "incorrect breadcrumb canonical reference")


def static_checks():
    pages = sorted(Path(p).as_posix() for p in glob.glob("**/index.html", recursive=True) if not p.startswith(("_", ".")))
    if len(pages) != 42:
        fail("page count", len(pages), "expected 42")
    titles, descs = {}, {}
    for p in pages:
        s = open(p, encoding="utf-8").read()
        check_localization(p, s)
        exp = "https://cnxpwr.com/" + ("" if p == "index.html" else p[: -len("index.html")])
        if len(re.findall(r"<h1[ >]", s)) != 1:
            fail(p, "H1 count != 1")
        if re.findall(r'rel="canonical" href="([^"]+)"', s) != [exp]:
            fail(p, "canonical wrong")
        hl = re.findall(r'hreflang="([^"]+)" href', s)
        if sorted(hl) != sorted(["zh-TW", "en", "ja", "x-default"]):
            fail(p, "hreflang", hl)
        t = re.search(r"<title>(.*?)</title>", s).group(1)
        d = re.search(r'name="description" content="([^"]*)"', s).group(1)
        # Guard the brand in the rendered page, social tags and structured data.
        if "崇瀚動力" in re.sub(r"\s+", "", unescape(s)) or "CHONEX" not in t:
            fail(p, "wrong company name or missing CHONEX title")
        if p == "index.html" and ("CHONEX POWER | 崇瀚動能" not in t or "崇瀚動能" not in d):
            fail(p, "homepage title or description is missing the approved Chinese brand")
        titles.setdefault(t, []).append(p); descs.setdefault(d, []).append(p)
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                check_structured_data(p, json.loads(m.group(1)), exp)
            except Exception as e:
                fail(p, "JSON-LD invalid", e)
        reviewed_source = claim_check_source(p, s)
        for w in BANNED:
            if w in reviewed_source:
                fail(p, "banned word", w)
        for href in re.findall(r'(?:href|src)="(/[^"#?]*)', s):
            f = href.lstrip("/")
            f = f + "index.html" if (f == "" or f.endswith("/")) else f
            if not os.path.exists(f):
                fail(p, "broken link", href)
        if '<img' in s and not re.search(r'<img[^>]+alt="[^"]+"', s):
            fail(p, "img without alt")
    for k, v in titles.items():
        if len(v) > 1:
            fail("duplicate title", k, v)
    for k, v in descs.items():
        if len(v) > 1:
            fail("duplicate description", v)
    sitemap = xml.dom.minidom.parse("sitemap.xml")
    locations = sorted(node.firstChild.data for node in sitemap.getElementsByTagName("loc"))
    if locations != sorted(ORIGIN + "/" + prefix + slug for prefix in PREFIX.values() for slug in PATHS):
        fail("sitemap URL set differs from approved pages")
    if open("sitemap.xml", encoding="utf-8").read().count("<loc>") != 42:
        fail("sitemap url count != 42")
    if "Sitemap: https://cnxpwr.com/sitemap.xml" not in open("robots.txt").read():
        fail("robots.txt missing sitemap")
    if not os.path.exists("404.html") or "noindex" not in open("404.html", encoding="utf-8").read():
        fail("404.html missing or indexable")
    # All generated files must match a fresh build, including error and crawler pages.
    outputs = pages + ["404.html","sitemap.xml","robots.txt",*[str(p) for p in Path("assets").glob("inquiry-*")]]
    # Match asset paths without treating a MIME type (e.g. image/png) as a path.
    legacy = re.compile(r"""/image/|(?:href=|src=|srcset=|content=|url\()\s*['"]?image/""", re.I)
    for file in outputs + ["assets/site.css", "assets/site.js"]:
        if Path(file).exists() and legacy.search(Path(file).read_text(encoding="utf-8")):
            fail(file, "legacy image directory is not allowed")
    before = {p: Path(p).read_bytes() if Path(p).exists() else None for p in outputs}
    subprocess.run([sys.executable, "_build/build.py"], check=True, stdout=subprocess.DEVNULL)
    for p in outputs:
        if Path(p).read_bytes() != before[p]:
            fail(p, "generated file differs from build output (hand-edited or not rebuilt)")
    return pages


async def check_inquiry(pg, base, prefix):
    # Capture browser navigation before it can open an external mail client.
    path = "/" + prefix + "contact/"
    lang = {"": "zh", "en/": "en", "jp/": "ja"}[prefix]
    copy = T[lang]["pages"]["contact"]
    for slug in PRODUCT_PATHS:
        product = slug.rstrip("/")
        await pg.goto(base + "/" + prefix + slug)
        targets = await pg.locator('main a[href*="?product="]').evaluate_all(
            "links => links.map(a => a.getAttribute('href'))")
        expected = {"microgrid":["evaluation"], "rental":["rental"]}.get(product,["quote", "datasheet"])
        if sorted(set(targets)) != sorted(f"{path}?product={product}&purpose={k}" for k in expected):
            fail(prefix, product, "wrong inquiry link", targets)
        for purpose in expected:
            await pg.goto(f"{base}{path}?product={product}&purpose={purpose}")
            selected = await pg.locator('[name="purpose"]:checked').evaluate_all("items => items.map(i => i.value)")
            if selected != [purpose] or await pg.input_value("select") != product:
                fail(prefix, product, purpose, "wrong preselection")
            links = await pg.locator(".langs a").evaluate_all("links => links.map(a => a.search)")
            if links != [f"?product={product}&purpose={purpose}"] * 3:
                fail(prefix, product, purpose, "preset lost on language change")

    await pg.goto(base + path + "?product=invalid&purpose=invalid#test")
    if await pg.locator('.langs a[href*="?"]').count():
        fail(path, "invalid parameters forwarded to language links")
    if await pg.input_value("select") or await pg.locator('input[type="checkbox"]:checked').count():
        fail(path, "unknown query values must be ignored")
    if await pg.locator("form :required").count() != 5 or await pg.locator("form .req").count() != 6:
        fail(path, "expected five required fields plus the purpose group")
    if await pg.locator("form .opt").count() != 4 or await pg.locator('[name="purpose"]').count() != 7:
        fail(path, "expected four optional fields and seven purposes")
    purposes = await pg.locator('[name="purpose"]').evaluate_all("boxes => boxes.map(b => b.value)")
    if sorted(purposes) != sorted(PURPOSES):
        fail(path, "unexpected purpose choices")
    await pg.evaluate("""() => {
        window.attempts = [];
        navigation.addEventListener('navigate', e => {
            e.preventDefault();
            attempts.push(e.destination.url);
        });
    }""")
    button = pg.locator('form button[type="submit"]')
    values = {"company": "A & B", "country": "TW", "name": "測試", "email": "qa+test@example.invalid",
              "when": "TBD", "qty": "1", "phone": "+000", "message": "試験 & test\n#2 + 50%"}
    for field, value in values.items():
        await pg.locator(f'[name="{field}"]').fill(value)
    for field, bad in (("company", "　 "), ("country", " "), ("name", " "), ("email", "bad")):
        control = pg.locator(f'[name="{field}"]')
        await control.fill(bad)
        await button.click()
        if await pg.evaluate("document.activeElement.name") != field:
            fail(path, "invalid field not focused", field)
        await control.fill(values[field])
    await button.click()
    if await pg.evaluate("document.activeElement.name") != "product":
        fail(path, "missing product not flagged")
    await pg.select_option("select", "motor")
    await button.click()
    if not await pg.is_visible("#purpose-err") or await pg.evaluate("document.activeElement.name") != "purpose":
        fail(path, "missing purpose not flagged")
    if await pg.evaluate("attempts.length"):
        fail(path, "invalid form triggered navigation")
    for key in ("quote", "partner"):
        await pg.check(f'[name="purpose"][value="{key}"]')
    if await pg.is_visible("#purpose-err"):
        fail(path, "purpose error was not cleared")
    await button.click()
    attempts = await pg.evaluate("attempts")
    if len(attempts) != 1:
        fail(path, "expected one mail draft")
        return
    mail = urlsplit(attempts[0])
    fields = parse_qs(mail.query)
    product_name = T[lang]["products"]["motor"]["name"]
    if (mail.scheme != "mailto" or mail.path != EMAIL or set(fields) != {"subject", "body"}
            or fields.get("subject") != [copy["mail_subject"].format(product=product_name)]):
        fail(path, "wrong email recipient, subject or parameters")
    values["product"] = product_name
    values["purpose"] = " / ".join(copy["purposes"][k] for k in ("quote", "partner"))
    body = fields.get("body", [""])[0].replace("\r\n", "\n")
    for key, value in values.items():
        separator = ":\n" if key == "message" else ": "
        if copy["f_" + key] + separator + value not in body:
            fail(path, "missing or malformed mail field", key)
    if not body.endswith(base + path):
        fail(path, "unexpected source URL in draft")


def browser_checks(pages):
    import asyncio, threading, http.server, functools
    from playwright.async_api import async_playwright
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8799), functools.partial(Quiet, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    async def run():
        async with async_playwright() as pw:
            exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
            b = await pw.chromium.launch(executable_path=exe, args=["--no-sandbox"]) if exe else await pw.chromium.launch()
            base = "http://127.0.0.1:8799"
            for w in WIDTHS:
                pg = await b.new_page(viewport={"width": w, "height": 900})
                pg.on("pageerror", lambda error: fail("browser error", error))
                await pg.route("**/fonts.g*/**", lambda r: r.abort())
                for p in pages:
                    u = "/" + p[: -len("index.html")]
                    await pg.goto(base + u)
                    sw = await pg.evaluate("document.documentElement.scrollWidth")
                    if sw > w:
                        fail(u, "horizontal overflow at", w, "scrollWidth", sw)
                if w == 375:
                    await pg.emulate_media(reduced_motion="reduce")
                    for prefix in PREFIX.values():
                        await pg.goto(base + "/" + prefix)
                        await pg.locator(".mnav summary").click()
                        await pg.locator('.mnav-panel a[href="#products"]').click()
                        await pg.wait_for_url(base + "/" + prefix + "#products")
                        if await pg.locator(".mnav[open]").count():
                            fail(prefix, "menu covers anchor target")
                        await pg.set_viewport_size({"width": 361, "height": 900})
                        if await pg.evaluate("document.documentElement.scrollWidth") > 361:
                            fail(prefix, "header overflows at 361px")
                        await pg.set_viewport_size({"width": w, "height": 900})
                        for fragment, dest in (("#products", "#products"), ("#technology", "#technology"), ("#applications", "applications/"), ("#news", "news/"), ("#tests", "news/")):
                            await pg.goto(base + "/" + prefix + fragment)
                            await pg.wait_for_url(base + "/" + prefix + dest)
                            await pg.goto(base + "/" + prefix)
                            await pg.evaluate("(fragment) => { location.hash = fragment; }", fragment)
                            await pg.wait_for_url(base + "/" + prefix + dest)
                        await pg.goto(base + "/" + prefix)
                        await pg.locator(".mnav summary").click()
                        await pg.locator('.mnav-panel a[href$="/news/"]').click()
                        await pg.wait_for_url(base + "/" + prefix + "news/")
                        await check_inquiry(pg, base, prefix)
                await pg.close()
            await b.close()
    asyncio.run(run())
    srv.shutdown()


if __name__ == "__main__":
    pages = static_checks()
    if "--browser" in sys.argv:
        browser_checks(pages)
    if fails:
        print("FAIL (%d)" % len(fails)); [print(" -", f) for f in fails]; sys.exit(1)
    print("PASS: %d pages%s" % (len(pages), ", 7 widths" if "--browser" in sys.argv else ""))
