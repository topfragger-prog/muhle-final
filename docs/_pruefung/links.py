"""Prüft interne Verweise und Sprachmetadaten der gebauten Website."""
import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = {
    "": ("de", "de_DE"), "en/": ("en", "en_GB"), "fr/": ("fr", "fr_FR"),
    "uk/": ("uk", "uk_UA"), "ru/": ("ru", "ru_RU"), "zh/": ("zh-Hans", "zh_CN"),
}
LOCAL = "https://local.test"
CSS_URL = re.compile(r"""url\(\s*(['"]?)([^'")]+)\1\s*\)""")


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.lang = ""
        self.ids = set()
        self.links = []
        self.base = ""
        self.meta = {}
        self.alternates = {}
        self.canonical = None
        self.schema = ""
        self.title = ""
        self.capture = None
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs_list):
        attrs = dict(attrs_list)
        if tag == "html":
            self.lang = attrs.get("lang")
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "base":
            self.base = attrs.get("href", "")
            return
        if tag == "meta":
            self.meta[attrs.get("name") or attrs.get("property")] = attrs.get("content")
        if tag == "link" and attrs.get("rel") == "alternate":
            self.alternates[attrs.get("hreflang")] = attrs.get("href")
            return
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs.get("href")
            return
        for attr in ("href", "src", "poster"):
            if attr in attrs:
                self.links.append((tag, attr, attrs[attr], attrs))
        for _, url in CSS_URL.findall(attrs.get("style", "")):
            self.links.append((tag, "url", url, attrs))
        if tag == "title":
            self.capture = "title"
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.capture = "schema"

    def handle_data(self, data):
        if self.capture:
            setattr(self, self.capture, getattr(self, self.capture) + data)

    def handle_endtag(self, tag):
        if tag in {"title", "script"}:
            self.capture = None


def main():
    slugs = sorted(p.name for p in ROOT.glob("*.html"))
    errors = []
    pages = {}
    for folder in LANGUAGES:
        for slug in slugs:
            rel = folder + slug
            if not (ROOT / rel).is_file():
                errors.append(f"{rel}: fehlt")
                continue
            pages[rel] = Page(ROOT / rel)

    origin = urlsplit(pages["index.html"].canonical or "")
    domain = f"{origin.scheme}://{origin.netloc}"

    def canonical(folder, slug):
        return f"{domain}/{folder}" + ("" if slug == "index.html" else slug)

    def alternates(slug):
        targets = {lang: canonical(folder, slug) for folder, (lang, _) in LANGUAGES.items()}
        return {**targets, "x-default": canonical("", slug)}

    counted = 0

    def check_link(rel, base, tag, attr, url, attrs):
        nonlocal counted
        absolute = urlsplit(urljoin(base, url))
        if absolute.scheme in ("mailto", "tel", "data", "blob"):
            return
        if absolute.netloc not in ("local.test", origin.netloc):
            if tag != "a" or attr != "href":
                errors.append(f"{rel}: externe Ressource {url}")
            return
        counted += 1
        target = unquote(absolute.path.lstrip("/"))
        if not target or target.endswith("/"):
            target += "index.html"
        if not (ROOT / target).is_file():
            errors.append(f"{rel}: {url} → {target} fehlt")
        elif absolute.fragment and target in pages and unquote(absolute.fragment) not in pages[target].ids:
            errors.append(f"{rel}: {url} → Sprungmarke fehlt")
        if "hreflang" in attrs and target in pages and attrs["hreflang"] != pages[target].lang:
            errors.append(f"{rel}: {url} → Link-Sprache stimmt nicht")

    sitemap_expected = {}
    for rel, page in pages.items():
        folder, _, slug = rel.rpartition("/")
        folder = folder + "/" if folder else ""
        lang, og_locale = LANGUAGES[folder]
        if page.lang != lang or page.meta.get("og:locale") != og_locale:
            errors.append(f"{rel}: lang oder og:locale stimmt nicht")
        if not page.title or not page.meta.get("description"):
            errors.append(f"{rel}: Titel oder Beschreibung fehlt")
        if folder and slug in pages:
            if (page.title, page.meta.get("description")) == (pages[slug].title, pages[slug].meta.get("description")):
                errors.append(f"{rel}: deutsche SEO-Texte übernommen")
        expected = canonical(folder, slug)
        if slug != "404.html":
            if page.canonical != expected or page.alternates != alternates(slug):
                errors.append(f"{rel}: canonical oder hreflang stimmt nicht")
            if "noindex" not in (page.meta.get("robots") or ""):
                sitemap_expected[expected] = alternates(slug)
        try:
            entity = next(v for v in json.loads(page.schema)["@graph"] if v["@id"] == expected + "#seite")
            if entity.get("inLanguage") != lang:
                raise ValueError("inLanguage")
        except (ValueError, KeyError, StopIteration):
            errors.append(f"{rel}: JSON-LD für diese Sprachfassung fehlt oder ist fehlerhaft")
        base = urljoin(f"{LOCAL}/{rel}", page.base)
        for tag, attr, url, attrs in page.links:
            check_link(rel, base, tag, attr, url, attrs)

    for path in (ROOT / "assets/css").glob("*.css"):
        rel = path.relative_to(ROOT).as_posix()
        for _, url in CSS_URL.findall(path.read_text(encoding="utf-8")):
            check_link(rel, f"{LOCAL}/{rel}", "css", "url", url, {})

    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    entries = ET.parse(ROOT / "sitemap.xml").findall("s:url", ns)
    sitemap_actual = {entry.findtext("s:loc", namespaces=ns): {
        alt.get("hreflang"): alt.get("href") for alt in entry.findall("x:link", ns)
        } for entry in entries}
    if sitemap_actual != sitemap_expected or len(entries) != len(sitemap_actual):
        errors.append("sitemap.xml: Seiten oder Sprachverweise weichen vom HTML ab")

    print(f"{len(pages)} Seiten, {counted} interne Verweise, {len(entries)} Sitemap-URLs, {len(errors)} Fehler")
    for error in errors:
        print(f"  {error}")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
