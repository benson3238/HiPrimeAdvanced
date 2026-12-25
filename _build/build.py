"""Build the cnxpwr.com release from reviewed static HTML, without network access."""

import argparse
from datetime import date, datetime, timezone, timedelta
from html.parser import HTMLParser
from pathlib import Path
import os
import re
import stat
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = "https://cnxpwr.com"
XML = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
XHTML = "{http://www.w3.org/1999/xhtml}"

# The release inventory is intentionally independent of the source directory.
# A truncated source tree or an old sitemap must fail before the first write.
APPLICATIONS = (
    "relief backup telecom events mapping construction agriculture cold-chain "
    "defense-coast glamping field-research ev-roadside hydrogen-recovery "
    "plant-commissioning plant-maintenance data-center-power ports-islands "
    "mobile-workstations"
).split()
SHARED = {"/", "/about/", "/technology/", "/contact/", "/applications/", "/manufacturing/"}
SHARED.update(f"/applications/{slug}/" for slug in APPLICATIONS)
SHARED.update({
    "/products/", "/products/fc-6000/", "/products/h2-5000/", "/products/hc-5000/",
    "/products/h2-80k/", "/generator/", "/microgrid/", "/motor/", "/rental/", "/news/", "/privacy/",
})
LANGS = {"zh-Hant": "", "en": "/en", "ja": "/jp"}
ROUTES = {prefix + route: lang for lang, prefix in LANGS.items() for route in SHARED}
REDIRECTS = {
    prefix + old: prefix + new for prefix in LANGS.values()
    for old, new in {"/charging/": "/products/hc-5000/",
                     "/uav-power/": "/products/fc-6000/"}.items()
}
ERROR_PAGES = {prefix.lstrip("/") + ("/" if prefix else "") + "404.html": lang
               for lang, prefix in LANGS.items()}
RELEASE_DATE = date.fromisoformat("2026-12-23")
GENERATED = {route[1:] + "index.html" for route in (*ROUTES, *REDIRECTS)}
GENERATED.update({*ERROR_PAGES, "sitemap.xml"})


def require(ok, message):
    if not ok:
        raise ValueError(message)


def regular(path):
    """Never follow symlinks or Windows junctions in an input or output tree."""
    st = path.lstat()
    require(not stat.S_ISLNK(st.st_mode) and
            not getattr(st, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
            f"Refusing linked path: {path}")
    return st


def inventory(directory, excluded=()):
    """Return root-relative POSIX paths; skip metadata and retired Pages paths."""
    require(stat.S_ISDIR(regular(directory).st_mode), f"Not a directory: {directory}")
    result = set()
    for folder, dirs, names in os.walk(directory, onerror=_walk_error):
        for name in dirs[:] + names:
            path = Path(folder) / name
            rel = path.relative_to(directory).as_posix()
            if rel in excluded:
                if name in dirs:
                    dirs.remove(name)
                continue
            st = regular(path)
            if name in names:
                require(stat.S_ISREG(st.st_mode), f"Not a file: {path}")
                result.add(rel)
    return result


def _walk_error(error):
    raise error


def match_files(actual, expected, where):
    require(actual == expected, f"{where}: missing {sorted(expected - actual)[:5]}, "
            f"unexpected {sorted(actual - expected)[:5]}")


class Head(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.language = ""
        self.canonical = []
        self.alternates = []
        self.refresh = []
        self.noindex = False
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "html":
            self.language = a.get("lang", "")
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical.append(a.get("href"))
            if "alternate" in rel and "hreflang" in a:
                self.alternates.append((a["hreflang"], a.get("href")))
        elif tag == "meta":
            if a.get("http-equiv", "").lower() == "refresh":
                self.refresh.append(a.get("content", ""))
            if a.get("name", "").lower() in {"robots", "googlebot", "bingbot"}:
                self.noindex |= bool(re.search(r"\b(noindex|none)\b", a.get("content", ""), re.I))


def check_alternates(entries, expected, name):
    links = dict(entries)
    require(len(links) == len(entries), f"Duplicate hreflang: {name}")
    require(links.pop("x-default", None) == expected["zh-Hant"], f"Missing or wrong x-default: {name}")
    require(links == expected, f"Missing or incorrect hreflang: {name}")


def check_language(head, language, where):
    valid = {"zh-Hant", "zh-Hant-TW", "zh-TW"} if language == "zh-Hant" else {language}
    require(head.language in valid, f"Wrong HTML language: {where}")


def validate(directory):
    """Verify the physical files, including redirects outside the sitemap."""
    tree = ET.parse(directory / "sitemap.xml")
    require(tree.getroot().tag == XML + "urlset", "Invalid sitemap namespace")
    mapped = {}
    for entry in tree.findall(XML + "url"):
        loc = entry.findtext(XML + "loc", "")
        require(loc not in mapped, f"Duplicate sitemap location: {loc}")
        stamps = entry.findall(XML + "lastmod")
        require(len(stamps) == 1 and stamps[0].text, f"Expected one lastmod: {loc}")
        modified = date.fromisoformat(stamps[0].text)
        require(modified.isoformat() == stamps[0].text and RELEASE_DATE <= modified <= datetime.now(timezone(timedelta(hours=8))).date(),
                f"Invalid or stale lastmod: {loc}")
        refs = entry.findall(XHTML + "link")
        require(all(el.get("rel") == "alternate" for el in refs), f"Invalid alternate link: {loc}")
        mapped[loc] = [(el.get("hreflang"), el.get("href")) for el in refs]
    match_files(set(mapped), {ORIGIN + r for r in ROUTES}, "sitemap.xml")
    for route, language in ROUTES.items():
        url = ORIGIN + route
        raw = (directory / route[1:] / "index.html").read_text(encoding="utf-8-sig")
        head = Head(raw)
        require(head.canonical == [url] and not head.refresh and not head.noindex,
                f"Not a single indexable canonical page: {route}")
        check_language(head, language, route)
        key = route.removeprefix(LANGS[language]) if language != "zh-Hant" else route
        mates = {lang: ORIGIN + prefix + key for lang, prefix in LANGS.items()}
        check_alternates(mapped[url], mates, f"sitemap {route}")
        check_alternates(head.alternates, mates, route)
        require(not re.search(r'(?i)\bsrc\s*=\s*["\'][^"\']*/assets/inquiry-live\.mjs', raw),
                f"Retired B09 frontend detected: {route}")
    for route, target in REDIRECTS.items():
        head = Head((directory / route[1:] / "index.html").read_text(encoding="utf-8-sig"))
        check_language(head, ROUTES[target], route)
        require(head.canonical == [ORIGIN + target] and len(head.refresh) == 1 and
                re.fullmatch(r"\s*0\s*;\s*(?i:url)\s*=\s*" + re.escape(ORIGIN + target) + r"\s*",
                             head.refresh[0]), f"Invalid redirect: {route}")
    for path, language in ERROR_PAGES.items():
        missing = Head((directory / path).read_text(encoding="utf-8-sig"))
        check_language(missing, language, path)
        require(missing.noindex and not missing.refresh, f"{path} must have noindex, without a redirect")


def plan(root):
    source = root / "_build" / "source"
    match_files(inventory(source), GENERATED, "_build/source")
    validate(source)
    output = {name: source / name for name in GENERATED}
    google = {p.name for p in root.glob("google*.html") if re.fullmatch(r"google[0-9a-f]+\.html", p.name)}
    require(google, "Missing Google verification HTML")
    for name in {"CNAME", "robots.txt", "llms.txt"} | google:
        file = root / name
        require(stat.S_ISREG(regular(file).st_mode), f"Invalid root file: {name}")
        text = file.read_text(encoding="utf-8-sig").strip()
        if name == "CNAME":
            require(text == "cnxpwr.com", "Unexpected CNAME")
        elif name == "robots.txt":
            require("Sitemap: " + ORIGIN + "/sitemap.xml" in text and
                    not re.search(r"(?im)^\s*disallow\s*:\s*/\s*(?:#.*)?$", text),
                    "Check sitemap and indexing rules in robots.txt")
        elif name == "llms.txt":
            linked = set(re.findall(r"\((" + re.escape(ORIGIN) + r"[^)#]*)", text))
            require(text.startswith("# ") and linked and linked <= {ORIGIN + r for r in ROUTES},
                    "llms.txt must link to canonical pages only")
        else:
            require(text == "google-site-verification: " + name, f"Invalid verification file: {name}")
        output[name] = file
    assets = inventory(root / "assets", excluded={"og-image.png"})
    require(assets, "Missing static assets")
    for rel in assets:
        require(not any(v.startswith(".") or v in {"_build", "_config.yml"} for v in Path(rel).parts),
                f"Unexpected internal asset: {rel}")
        output["assets/" + rel] = root / "assets" / rel
    return output


def destination(root, path):
    if path is None:
        return root
    out = path.expanduser().resolve()
    require(out != root and not out.is_relative_to(root) and not root.is_relative_to(out),
            "--out must be a separate directory outside the repository")
    return out


def preflight(root, out, planned):
    if out == root:
        # Only generated files can change. Validate every parent before writing.
        for rel in GENERATED:
            target = root / rel
            for parent in target.parents:
                if parent == root:
                    break
                if parent.exists() or parent.is_symlink():
                    require(stat.S_ISDIR(regular(parent).st_mode), f"Not a directory: {parent}")
            if target.exists() or target.is_symlink():
                require(stat.S_ISREG(regular(target).st_mode), f"Not a file: {target}")
    elif out.exists():
        extra = inventory(out) - set(planned)
        require(not extra, f"Use a clean output directory. Unrelated files: {sorted(extra)[:5]}")


def write_changed(target, data):
    if target.is_file() and target.read_bytes() == data:
        return False
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as tmp:
        name = Path(tmp.name)
        try:
            tmp.write(data)
            tmp.close()
            name.chmod(0o644)
            os.replace(name, target)
        finally:
            tmp.close()
            name.unlink(missing_ok=True)
    return True


def build(root, out):
    planned = plan(root)
    preflight(root, out, planned)
    selected = GENERATED if out == root else set(planned)
    changed = 0
    for rel in sorted(selected):
        changed += write_changed(out / rel, planned[rel].read_bytes())
    print(f"Built {len(selected)} files in {out} ({changed} changed)")


def cli(action):
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, help="isolated static directory outside this repository")
    args = parser.parse_args()
    try:
        action(ROOT, destination(ROOT, args.out))
    except (OSError, ValueError, ET.ParseError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")


if __name__ == "__main__":
    cli(build)
