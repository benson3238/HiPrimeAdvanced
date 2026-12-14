# -*- coding: utf-8 -*-
"""Opt-in, offline browser test. All HTTP traffic is intercepted; no real mail."""
import json
import mimetypes
import tempfile
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
from build_preview import build_preview, ROOT, PREFIXES, SLUGS, ROBOTS

ORIGIN = "https://qa.example.invalid"
SITEKEY = "mock-sitekey"
ID = "CNX-RFQ-20261214-0001"
TS = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit"
STUB = """
window.__cnxChallenges=[];
window.turnstile={
  ready(cb){cb()},
  render(el,opts){
    const n=window.__cnxChallenges.push({action:opts.action,cData:opts.cData,sitekey:opts.sitekey});
    const x=document.createElement('div');x.textContent='Mock verification';x.style.width='150px';el.appendChild(x);
    setTimeout(()=>opts.callback('mock-token-'+n),30);
    return 'mock-widget-'+n;
  },
  remove(){}
};
"""


def run():
    originals = {p+s+"index.html": (ROOT/(p+s+"index.html")).read_bytes() for p in PREFIXES for s in SLUGS}
    with tempfile.TemporaryDirectory(prefix="cnx-qa-") as tmp:
        output = build_preview(Path(tmp)/"preview", ORIGIN, SITEKEY)
        assert len(list(output.rglob("index.html"))) == 24
        assert all(ROBOTS in p.read_text(encoding="utf-8") for p in output.rglob("index.html"))
        assert all((ROOT/p).read_bytes()==b for p,b in originals.items())
        assert not (output/"sitemap.xml").exists()
        for target in ("https://cnxpwr.com", "https://www.cnxpwr.com"):
            try:
                build_preview(Path(tmp)/"forbidden", target, SITEKEY)
            except ValueError:
                pass
            else:
                raise AssertionError("production origin accepted")
        with sync_playwright() as pw:
            chrome = Path("/usr/bin/google-chrome")
            browser = pw.chromium.launch(executable_path=str(chrome), args=["--no-sandbox"]) if chrome.exists() else pw.chromium.launch()
            context = browser.new_context(viewport={"width":320,"height":900},service_workers="block")
            posts, external, responses, errors = [], [], [], []
            def route(r):
                u = urlsplit(r.request.url)
                if r.request.url == TS:
                    external.append("turnstile-stub")
                    r.fulfill(status=200,content_type="application/javascript",body=STUB)
                    return
                if u.scheme+"://"+u.netloc != ORIGIN:
                    r.abort()
                    return
                if u.path == "/api/inquiry":
                    assert r.request.method == "POST"
                    posts.append(json.loads(r.request.post_data))
                    status,body = responses.pop(0) if responses else (200,{"ok":True,"inquiryId":ID,"duplicate":False})
                    r.fulfill(status=status,content_type="application/json",body=json.dumps(body))
                    return
                rel=u.path.lstrip("/")
                path=(output/rel).resolve()
                if not path.is_relative_to(output):
                    r.abort()
                    return
                if path.is_dir():
                    path=path/"index.html"
                if not path.is_file():
                    r.fulfill(status=404,body="not found")
                    return
                kind="application/javascript" if path.suffix==".mjs" else (mimetypes.guess_type(str(path))[0] or "application/octet-stream")
                r.fulfill(status=200,content_type=kind,body=path.read_bytes())
            context.route("**/*",route)
            page=context.new_page()
            page.on("pageerror",lambda e: errors.append(str(e)))
            def open_page(prefix):
                page.goto(ORIGIN+"/"+prefix+"contact/?product=generator&purpose=quote")
                page.wait_for_selector('#cnx-online-preview:not([hidden])')
                for k,v in {"company":"Fictional Co.","country":"TW","name":"QA User","email":"qa@example.invalid","message":"QA only"}.items():
                    page.locator('[name="'+k+'"]').fill(v)
                assert page.locator('[name="product"]').input_value()=="generator"
                assert page.locator('[name="purpose"][value="quote"]').is_checked()
                assert page.evaluate("document.documentElement.scrollWidth")<=320
            button=page.locator("#cnx-online-preview button")
            for prefix,lang in PREFIXES.items():
                before=len(external)
                open_page(prefix)
                assert len(external)==before, "Turnstile loaded before user clicked"
                n=len(posts)
                page.evaluate("""() => {const b=document.querySelector('#cnx-online-preview button');b.click();b.click()}""")
                page.wait_for_selector('#cnx-online-preview[data-phase="received"]')
                assert len(posts)==n+1
                assert posts[-1]["lang"]==lang and posts[-1]["product"]=="generator"
                assert posts[-1]["purposes"]==["quote"] and posts[-1]["turnstileToken"]=="mock-token-1"
                assert page.evaluate("window.__cnxChallenges[0].cData")==posts[-1]["requestId"]
                assert ID in page.locator("#cnx-online-preview [role=status]").inner_text()
                assert button.is_disabled()
                assert page.locator('form button[type="submit"]').is_disabled()
                print("PASS preview "+lang+" / one request / confirmed receipt / 320px")
            open_page("")
            responses.extend([(503,{"ok":False,"code":"RECEIPT_UNKNOWN"}),(200,{"ok":True,"inquiryId":ID,"duplicate":True})])
            n=len(posts)
            button.click()
            page.wait_for_selector('#cnx-online-preview[data-phase="uncertain"]')
            assert page.locator('[name="company"]').is_disabled()
            rid=posts[-1]["requestId"]
            assert rid in page.locator("#cnx-online-preview [role=status]").inner_text()
            button.click()
            page.wait_for_selector('#cnx-online-preview[data-phase="received"]')
            assert len(posts)==n+2
            first,second=posts[-2:]
            assert first["requestId"]==second["requestId"]
            assert first["turnstileToken"]!=second["turnstileToken"]
            assert {k:v for k,v in first.items() if k!="turnstileToken"}=={k:v for k,v in second.items() if k!="turnstileToken"}
            print("PASS uncertain receipt retains same payload / fresh token / manual retry")
            open_page("en/")
            page.locator('[name="email"]').fill("qa@example.com")
            n=len(posts)
            button.click()
            assert len(posts)==n
            assert page.locator("#cnx-online-preview[data-phase=ready]").count()==1
            assert ".invalid" in page.locator("#cnx-online-preview [role=status]").inner_text()
            print("PASS non-test address refused")
            assert not errors, errors
            browser.close()
    print("PASS preview source isolation and offline mocked browser cases")


if __name__=="__main__":
    run()
