# -*- coding: utf-8 -*-
"""cnxpwr.com V2.3 驗收檢查（開發方自我檢查與 Claude 驗收共用）。
用法（專案根目錄）：
  python3 _build/build.py          # 先重建
  python3 _build/check_site.py     # 靜態檢查
  python3 _build/check_site.py --browser   # 加做 7 種寬度溢出檢查（需 playwright + chromium）
結果全部 PASS 才可交付驗收。
"""
import glob, json, os, re, sys, subprocess, xml.dom.minidom

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
BANNED = ["首台", "首創", "零碳", "即將公佈", "UPS", "專利", "Taiwan's first", "Taiwan First", "台湾初", "無人搬送車",
          "Patented", "Seal-less", "シールレス", "特許", "純水", "3 倍", "3倍", "> 3", "THD", "J1939", "防爆",
          "Coming Soon", "近日公開", "service@cnxpwr.com", "cdn.tailwindcss.com", "font-awesome"]
WIDTHS = [320, 375, 390, 768, 1024, 1280, 1920]
fails = []


def fail(*a):
    fails.append(" | ".join(str(x) for x in a))


def static_checks():
    pages = sorted(p for p in glob.glob("**/index.html", recursive=True) if not p.startswith(("_", ".")))
    if len(pages) != 24:
        fail("page count", len(pages), "expected 24")
    titles, descs = {}, {}
    for p in pages:
        s = open(p, encoding="utf-8").read()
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
        titles.setdefault(t, []).append(p); descs.setdefault(d, []).append(p)
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                json.loads(m.group(1))
            except Exception as e:
                fail(p, "JSON-LD invalid", e)
        vis = re.sub(r"<script.*?</script>", "", s, flags=re.S)
        for w in BANNED:
            if w in vis:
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
    xml.dom.minidom.parse("sitemap.xml")
    if open("sitemap.xml", encoding="utf-8").read().count("<loc>") != 24:
        fail("sitemap url count != 24")
    if "Sitemap: https://cnxpwr.com/sitemap.xml" not in open("robots.txt").read():
        fail("robots.txt missing sitemap")
    if not os.path.exists("404.html") or "noindex" not in open("404.html", encoding="utf-8").read():
        fail("404.html missing or indexable")
    # generated files must match content.py (no hand edits)
    before = {p: open(p, encoding="utf-8").read() for p in pages}
    subprocess.run([sys.executable, "_build/build.py"], check=True, stdout=subprocess.DEVNULL)
    for p in pages:
        if open(p, encoding="utf-8").read() != before[p]:
            fail(p, "generated HTML differs from build output (hand-edited or not rebuilt)")
    return pages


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
            for w in WIDTHS:
                pg = await b.new_page(viewport={"width": w, "height": 900})
                await pg.route("**/fonts.g*/**", lambda r: r.abort())
                for p in pages:
                    u = "/" + p[: -len("index.html")]
                    await pg.goto("http://127.0.0.1:8799" + u)
                    sw = await pg.evaluate("document.documentElement.scrollWidth")
                    if sw > w:
                        fail(u, "horizontal overflow at", w, "scrollWidth", sw)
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
