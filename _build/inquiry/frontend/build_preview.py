# -*- coding: utf-8 -*-
"""Create an isolated B09 test preview; never overwrite the production build."""
import argparse
import html
import json
import re
import shutil
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PREFIXES = {"": "zh-TW", "en/": "en", "jp/": "ja"}
SLUGS = ("", "generator/", "microgrid/", "rental/", "charging/", "motor/", "uav-power/", "applications/", "news/", "about/", "contact/", "privacy/")
WARNING = {
    "zh-TW": "隔離測試預覽：請勿輸入真實客戶資料或寄出真實郵件。原 Email 功能保留；線上測試僅接受 .invalid 信箱。",
    "en": "Isolated test preview: do not enter real customer data or send real emails. The original email option remains; online testing accepts .invalid addresses only.",
    "ja": "隔離テストのプレビューです。実際のお客様情報の入力やメール送信は行わないでください。従来のメール機能は維持し、オンラインテストは .invalid アドレスのみ受け付けます。",
}
MARKER = '<button class="btn btn-primary" type="submit" disabled>'
ROBOTS = '<meta name="robots" content="noindex, nofollow">'
FILES = ("inquiry-core.mjs", "inquiry-ui.mjs", "inquiry-preview.mjs", "inquiry-preview.css")


def checked_config(origin, site_key):
    if not re.fullmatch(r"https://[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?", origin or "") or ".." in origin:
        raise ValueError("Use an exact, approved non-production HTTPS origin.")
    if origin in ("https://cnxpwr.com", "https://www.cnxpwr.com"):
        raise ValueError("Production origin is forbidden for this preview.")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,200}", site_key or ""):
        raise ValueError("A valid public test site key is required.")


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError("Unexpected source marker: " + old)
    return source.replace(old, new, 1)


def decorate(source, lang, origin, site_key, contact):
    if '<meta name="robots"' in source:
        raise ValueError("Unexpected existing robots tag in generated index page.")
    source = replace_once(source, "</head>", ROBOTS + "\n</head>")
    if not contact:
        return source
    if source.count('id="inquiry"') != 1 or "cnx-online-preview" in source:
        raise ValueError("Unexpected inquiry source markup.")
    # Never include the production loader in a test build.
    source = source.replace('<script type="module" src="/assets/inquiry-live.mjs"></script>', '')
    source = source.replace('<link rel="stylesheet" href="/assets/inquiry-live.css">', '')
    config = html.escape(json.dumps({"mode": "test", "lang": lang, "origin": origin, "siteKey": site_key}, ensure_ascii=False), quote=True)
    panel = (
        '<p class="cnx-preview-warning" role="note">' + html.escape(WARNING[lang]) + '</p>\n'
        '<section id="cnx-online-preview" hidden data-cnx-config=\'' + config + '\' aria-labelledby="cnx-preview-title">'
        '<h2 id="cnx-preview-title"></h2><p class="cnx-intro"></p><div class="cnx-widget"></div>'
        '<button type="button" class="btn btn-primary" disabled></button>'
        '<p role="status" aria-live="polite" tabindex="-1"></p></section>\n'
    )
    source = replace_once(source, MARKER, panel + MARKER)
    source = replace_once(source, "</head>", '<link rel="stylesheet" href="/assets/inquiry-preview.css">\n</head>')
    source = replace_once(source, "</body>", '<script type="module" src="/assets/inquiry-preview.mjs"></script>\n</body>')
    return source


def build_preview(output, origin, site_key):
    checked_config(origin, site_key)
    output = Path(output).expanduser().resolve()
    if output == ROOT or (output.is_relative_to(ROOT) and not output.is_relative_to(ROOT / "_build")):
        raise ValueError("Refusing to write inside the production website tree.")
    if output.exists():
        raise FileExistsError("Output already exists; no overwrite permitted.")
    if not output.parent.is_dir():
        raise ValueError("Output parent directory must already exist.")
    pages = [(prefix + slug + "index.html", lang, slug == "contact/") for prefix, lang in PREFIXES.items() for slug in SLUGS]
    for relative, _, _ in pages:
        if not (ROOT / relative).is_file():
            raise FileNotFoundError(relative)
    staging = Path(tempfile.mkdtemp(prefix=".cnx-test-", dir=output.parent))
    try:
        shutil.copytree(ROOT / "assets", staging / "assets", ignore=shutil.ignore_patterns("inquiry-live.*"))
        for name in FILES:
            shutil.copy2(HERE / name, staging / "assets" / name)
        for relative, lang, contact in pages:
            dest = staging / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(decorate((ROOT / relative).read_text(encoding="utf-8"), lang, origin, site_key, contact), encoding="utf-8")
        error_page = (ROOT / "404.html").read_text(encoding="utf-8")
        if '<meta name="robots" content="noindex">' in error_page:
            error_page = error_page.replace('<meta name="robots" content="noindex">', ROBOTS, 1)
        else:
            error_page = replace_once(error_page, "</head>", ROBOTS + "</head>")
        (staging / "404.html").write_text(error_page, encoding="utf-8")
        (staging / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
        (staging / "PREVIEW_ONLY.txt").write_text("ISOLATED TEST ONLY — DO NOT DEPLOY TO cnxpwr.com. No real customer data or real mail. Keep access restricted.\n", encoding="utf-8")
        # The default website, sitemap and tracked sources are untouched.
        staging.rename(output)
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--origin", required=True, help="Approved isolated HTTPS test origin, no trailing slash")
    parser.add_argument("--site-key", required=True, help="Public Turnstile test site key, never a secret")
    parser.add_argument("--output", required=True, type=Path, help="New, non-production output directory")
    args = parser.parse_args()
    print(build_preview(args.output, args.origin, args.site_key))
