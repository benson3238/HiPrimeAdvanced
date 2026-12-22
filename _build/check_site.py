"""Read-only release verification. No subprocesses, network or generated files."""

import sys
sys.dont_write_bytecode = True

from collections import Counter
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit

from build import ERROR_PAGES, GENERATED, ORIGIN, REDIRECTS, ROUTES, cli, inventory, match_files, plan, require, validate


class Dependencies(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.urls = set()
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for prop in ("src", "poster", "href", "data-img"):
            if a.get(prop):
                self.urls.add(a[prop])
        if tag == "meta" and (a.get("property") or a.get("name")) in {"og:image", "twitter:image"}:
            self.urls.add(a.get("content") or "")
        for prop in ("srcset", "imagesrcset"):
            value = a.get(prop)
            if value and "data:" not in value:
                for part in value.split(","):
                    if part.strip():
                        self.urls.add(part.split()[0])


def verify_dependencies(out, files):
    missing = set()
    for rel in GENERATED - {"sitemap.xml"}:
        route = "/" + rel.removesuffix("index.html")
        parser = Dependencies((out / rel).read_text(encoding="utf-8-sig"))
        for value in parser.urls:
            url = urlsplit(urljoin(ORIGIN + route, value))
            if url.scheme not in {"http", "https"} or url.hostname != "cnxpwr.com":
                continue
            key = unquote(url.path).lstrip("/")
            if not key or key.endswith("/"):
                key += "index.html"
            if key not in files:
                missing.add((rel, value))
    require(not missing, f"Missing local pages or resources: {sorted(missing)[:6]}")


def check(root, out):
    # Compare every expected file to the byte stream used by the builder. Do not
    # rebuild in place during QA: a stale output must stay available to inspect.
    planned = plan(root)
    files = set(planned)
    if out == root:
        present = inventory(root, excluded={".git", "_build", "image", "assets/og-image.png"})
        match_files({name for name in present if name.endswith(".html")},
                    {name for name in files if name.endswith(".html")}, "root HTML")
    else:
        match_files(inventory(out), files, "--out")
    changed = []
    for name, source in planned.items():
        target = out / name
        if source != target and (not target.is_file() or source.read_bytes() != target.read_bytes()):
            changed.append(name)
    require(not changed, f"Missing or different from the source: {sorted(changed)[:8]}")
    validate(out)
    verify_dependencies(out, files)
    langs = Counter(ROUTES.values())
    print(f"OK: {out}\n{len(ROUTES)} canonical pages {dict(langs)}, "
          f"{len(REDIRECTS)} redirects, {len(ERROR_PAGES)} noindex 404 pages, sitemap and local resources. "
          f"{len(files)} public files.")


if __name__ == "__main__":
    cli(check)
