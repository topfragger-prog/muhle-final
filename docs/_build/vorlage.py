# -*- coding: utf-8 -*-
"""Gemeinsame Vorlagen: Kopf, Navigation, Fuß, Logo, Bildplätze, SEO.
Jede Seite wird über page() zusammengesetzt, damit nichts auseinanderläuft.
Alle sichtbaren Texte kommen über t() aus _build/i18n/<sprache>.py."""
import html as _h
import json
import os
import re
import struct

import config as C
import i18n as I
import logo_paths as L
from i18n import t

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
P = C.PRAXIS

# Gesammelte Bestätigungs-Vermerke (werden als Liste ausgegeben, nur aus der deutschen Fassung)
BESTAETIGEN = []


def esc(s):
    return _h.escape(s, quote=True)


def lang():
    return I.lang()


def is_de():
    return I.lang().code == "de"


def pr(key):
    """Praxisangabe in der aktuellen Sprache (Sprechzeiten, Termine, Abrechnung)."""
    return t("praxis." + key)


# ---------------------------------------------------------------------------
# Kleine Bausteine
# ---------------------------------------------------------------------------
def todo(text="…"):
    """Sichtbarer Platzhalter für unbestätigte Angaben."""
    return '<span class="todo">【%s】</span>' % text


def confirm(page, text):
    """Nachweispflichtige Angabe: nur als HTML-Kommentar, nie im Seitentext."""
    if is_de():
        BESTAETIGEN.append((page, text))
    return "<!-- VOR VERÖFFENTLICHUNG BESTÄTIGEN: %s -->" % text.replace("--", "–")


def termin_href():
    z = C.TERMIN_ZIEL
    if z == "telefon":
        return "tel:" + P["tel_href"]
    if z == "extern" and C.TERMIN_EXTERN_URL:
        return C.TERMIN_EXTERN_URL
    return "kontakt.html#termin"


def btn(href, label, kind="", attrs=""):
    cls = "btn" + ((" " + kind) if kind else "")
    return '<a class="%s" href="%s"%s><span>%s</span></a>' % (cls, esc(href), attrs, label)


def termin_btn(label=None, kind=""):
    ext = ' rel="noopener noreferrer" target="_blank"' if (C.TERMIN_ZIEL == "extern" and C.TERMIN_EXTERN_URL) else ""
    return btn(termin_href(), label or t("btn.termin"), kind, ' data-booking="%s"%s' % (C.TERMIN_ZIEL, ext))


def tel_link(cls="lnk"):
    return '<a class="%s" href="tel:%s">%s</a>' % (cls, P["tel_href"], P["tel"])


def mail_link(cls="lnk"):
    return '<a class="%s" href="mailto:%s">%s</a>' % (cls, P["mail"], P["mail"])


def details(summary, body, open_=False, cls=""):
    return ('<details class="acc%s"%s><summary><span>%s</span><i aria-hidden="true"></i></summary>'
            '<div class="acc-b">%s</div></details>' % ((" " + cls) if cls else "", " open" if open_ else "", summary, body))


# ---------------------------------------------------------------------------
# Logo (inline, ein SVG für alle Seiten; Farbe über currentColor / --logo-accent)
# ---------------------------------------------------------------------------
def logo(variant="quer", cls="logo"):
    if variant == "quer":
        vb, wm = L.QUER_VIEWBOX, L.QUER_WORDMARK
    elif variant == "mono":
        vb, wm = L.MONO_VIEWBOX, ""
    else:
        vb, wm = L.VIEWBOX, L.WORDMARK
    return ('<svg class="%s" viewBox="%s" aria-hidden="true" focusable="false">'
            '<path class="logo-hm" d="%s"/>'
            '<path class="logo-path" d="%s" pathLength="1"/>'
            '<path class="logo-plane" d="%s" transform="%s"/>'
            '%s</svg>' % (cls, vb, L.HM, L.SWOOSH, L.PLANE, L.PLANE_T,
                          ('<path class="logo-wm" d="%s"/>' % wm) if wm else ""))


# ---------------------------------------------------------------------------
# Bilder: ein Schlüssel = eine Datei assets/img/<schlüssel>.jpg
# Alternativtexte stehen je Sprache in i18n (T["ALT"]).
# Die deutschen Motivbeschreibungen dienen der internen Bildliste.
# ---------------------------------------------------------------------------
MOTIVE = {
    "gespraech":   "Sprechstunde, Gespräch am Schreibtisch",
    "praxis-raum": "Praxis, Behandlungsraum",
    "empfang":     "Praxis, Empfang",
    "detail":      "Praxis, Detail (Material, Licht)",
    "labor":       "Diagnostik, Labor",
    "labor2":      "Diagnostik, Laborarbeitsplatz",
    "mikrobiom":   "Ernährung, frische Lebensmittel",
    "ernaehrung":  "Ernährung, Mahlzeit",
    "mayr":        "Mayr-Medizin, Gemüse",
    "kraeuter":    "Naturheilkunde, Kräuter",
    "wasser":      "Regulation, Wasser",
    "haende":      "Osteopathie, Hände",
    "akupunktur":  "Akupunktur, Nadeln und Behandlung",
    "schmerz":     "Schmerzmedizin, Untersuchung",
    "onko":        "Onkologie, Mistel",
    "hormone":     "Hormonmedizin, Diagnostik",
    "bewegung":    "Longevity, Bewegung",
    "schlaf":      "Longevity, Schlaf und Regeneration",
    "wald":        "Natur, Schwarzwald",
    "wald2":       "Natur, Nebel",
    "allee":       "Baden-Baden, Lichtentaler Allee",
    "portrait":    "Porträt Dr. Muhle, hochformatig",
    "portrait2":   "Porträt Dr. Muhle, querformatig",
    "team1":       "Team, Porträt 1",
    "team2":       "Team, Porträt 2",
    "team3":       "Team, Porträt 3",
    "flug":        "Flugmedizin, Wolken",
    "cockpit":     "Flugmedizin, Cockpit",
    "fliegerarzt": "Flugmedizin, Untersuchung (Sehtest o. ä.)",
    "stadt":       "Baden-Baden, Luftbild",
    "stadt2":      "Baden-Baden, Dächer",
    "stadt3":      "Baden-Baden, Lage",
    "stadt4":      "Baden-Baden, Stadt",
    "hero-poster": "Standbild aus dem Hero-Video",
}


def alt_text(key, code=None):
    T = I.t_in(code, "ALT") if code else t("ALT")
    if key not in T:
        I._abbruch("Fehlender Bildtext ALT.%s in %s.py" % (key, code or lang().code))
    return T[key]


USED = {}           # schlüssel -> [seiten] (deutsche Fassung)
_REVEALS = ["curtain", "rise", "wipe-l", "focus", "wipe-r"]
_state = {"page": "", "rv": 0}


def _jpeg_size(path):
    try:
        with open(path, "rb") as f:
            data = f.read()
        i = 2
        while i < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            m = data[i + 1]
            if m in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            seg = struct.unpack(">H", data[i + 2:i + 4])[0]
            i += 2 + seg
    except OSError:
        pass
    return None


def has_img(key):
    return os.path.exists(os.path.join(ROOT, "assets", "img", key + ".jpg"))


def img(key, ratio="r-43", cls="", eager=False, sizes="(min-width: 64rem) 50vw, 100vw", reveal=True):
    """<figure> mit Foto – oder deutlich erkennbarem Platzhalter."""
    alt = alt_text(key)
    if is_de():
        USED.setdefault(key, [])
        if _state["page"] not in USED[key]:
            USED[key].append(_state["page"])
        elif _state["page"] not in ("404.html",):
            print("  Hinweis: Bild %s doppelt auf %s" % (key, _state["page"]))
    rv = ""
    if reveal:
        rv = ' data-reveal="%s"' % _REVEALS[_state["rv"] % len(_REVEALS)]
        _state["rv"] += 1
    klass = "fig %s%s" % (ratio, (" " + cls) if cls else "")
    if has_img(key):
        wh = _jpeg_size(os.path.join(ROOT, "assets", "img", key + ".jpg")) or (1600, 1000)
        a = 'src="assets/img/%s.jpg" alt="%s" width="%d" height="%d" decoding="async"' % (key, esc(alt), wh[0], wh[1])
        a += ' fetchpriority="high"' if eager else ' loading="lazy"'
        return '<figure class="%s"%s><img %s sizes="%s"></figure>' % (klass, rv, a, sizes)
    motif = MOTIVE[key] if is_de() else alt or key
    return ('<figure class="%s is-ph"%s role="img" aria-label="%s">'
            '<span class="ph" aria-hidden="true">'
            '<svg viewBox="0 0 24 18" fill="none" stroke="currentColor" stroke-width="1">'
            '<rect x=".5" y=".5" width="23" height="17" rx="1"/><circle cx="7" cy="6" r="1.8"/>'
            '<path d="M1 14.5 8 8l4.5 4L17 7.5l6 6.5"/></svg>'
            '<b>%s</b><code>assets/img/%s.jpg</code></span></figure>'
            % (klass, rv, esc(t("bild.platzhalter", motiv=motif)), esc(motif), key))


def band(key):
    """Ganzflächiges Bildband als Rhythmus."""
    return '<div class="band">%s</div>' % img(key, ratio="r-band", sizes="100vw")


# ---------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------
SCHWERPUNKT_SLUGS = ["ernaehrungsmedizin.html", "hormonmedizin.html", "schmerzmedizin.html",
                     "osteopathie.html", "akupunktur-tcm.html", "integrative-onkologie.html"]


def schwerpunkte():
    names = t("SCHWERPUNKTE")
    return [(s, names[s]) for s in SCHWERPUNKT_SLUGS]


def nav_items():
    n = t("NAV")
    slugs = ["funktionelle-medizin.html", "longevity.html", "leistungen.html", "ueber-mich.html"]
    if C.TEAM_SICHTBAR:
        slugs.append("team.html")
    slugs += ["flugmedizin.html", "kontakt.html"]
    return [(s, n[s]) for s in slugs]


def _section_of(slug):
    if slug in SCHWERPUNKT_SLUGS:
        return "leistungen.html"
    return slug


def lang_href(slug, ziel):
    """Relativer Link von der aktuellen Seite auf dieselbe Seite in Sprache ziel."""
    if ziel is lang():
        return slug
    return lang().rel + ziel.ordner + slug


def lang_switch(slug, mobile=False):
    cur = lang()
    items = "".join('<li><a href="%s" lang="%s" hreflang="%s"%s>%s</a></li>'
                    % (lang_href(slug, s), s.hreflang, s.hreflang,
                       ' aria-current="true"' if s is cur else "", s.name) for s in I.SPRACHEN)
    if mobile:
        return '<nav class="menu-lang" aria-label="%s"><ul>%s</ul></nav>' % (t("lang.nav"), items)
    return ('<details class="lang" data-lang><summary aria-label="%s"><span aria-hidden="true">%s</span>'
            '<i aria-hidden="true"></i></summary><ul class="lang-list">%s</ul></details>'
            % (esc(t("lang.aria", name=cur.name)), cur.kurz, items))


def header(slug):
    cur = _section_of(slug)
    li = "".join('<li><a href="%s"%s>%s</a></li>'
                 % (h, ' aria-current="page"' if h == cur else "", x) for h, x in nav_items())
    sub = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == slug else "", x)
                  for h, x in schwerpunkte())
    return """<a class="skip" href="#inhalt">%s</a>
<header class="head" data-head>
  <div class="wrap head-in">
    <a class="brand" translate="no" href="index.html" aria-label="%s">
      <img class="logo logo-final" src="assets/logo/HM_Logo_final_transparent_3.png" alt="" width="3053" height="1530">
      <img class="logo logo-final logo-final-hell" src="assets/logo/HM_Logo_final_transparent_3_hell.png" alt="" width="3053" height="1530">
    </a>
    <nav class="nav" aria-label="%s"><ul>%s</ul></nav>
    <div class="head-act">
      %s
      %s
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" data-menu-open>
        <span class="menu-lines" aria-hidden="true"></span><span class="menu-label">%s</span>
      </button>
    </div>
  </div>
  <div class="menu" id="menu" data-menu hidden>
    <div class="wrap menu-in">
      <nav aria-label="%s"><ul class="menu-main">%s</ul>
        <p class="menu-sub-h">%s</p><ul class="menu-sub">%s</ul></nav>
      %s
      <div class="menu-foot">
        <p>%s<br>%s %s</p>
        <p>%s<br>%s</p>
        %s
      </div>
    </div>
  </div>
</header>""" % (t("skip"), esc(t("brand.aria")),
                t("nav.aria"), li, lang_switch(slug),
                termin_btn(t("btn.termin_kurz"), "btn-sm head-cta"), t("menu.label"), t("menu.aria"), li,
                t("menu.schwerpunkte"), sub, lang_switch(slug, mobile=True),
                P["strasse"], P["plz"], P["ort"], tel_link(), pr("sprechzeiten"), termin_btn())


def footer():
    n = t("NAV")
    med = [("funktionelle-medizin.html", n["funktionelle-medizin.html"]), ("longevity.html", n["longevity.html"]),
           ("leistungen.html", t("foot.alle_leistungen"))] + schwerpunkte()
    prax = [("ueber-mich.html", n["ueber-mich.html"])]
    if C.TEAM_SICHTBAR:
        prax.append(("team.html", n["team.html"]))
    prax += [("flugmedizin.html", n["flugmedizin.html"]), ("kontakt.html", t("foot.kontakt_anfahrt"))]
    recht = [("impressum.html", t("recht.impressum")), ("datenschutz.html", t("recht.datenschutz")),
             ("haftungsausschluss.html", t("recht.haftung"))]
    ul = lambda xs: "<ul>%s</ul>" % "".join('<li><a class="lnk" href="%s">%s</a></li>' % x for x in xs)
    chat = ""
    if C.CHAT_AKTIV:
        chat = ('<button class="btn btn-line-light btn-sm" type="button" data-chat-open>'
                '<span>%s</span></button>' % t("foot.chat_btn"))
    return """<footer class="foot" data-foot>
  <div class="wrap">
    <div class="foot-top">
      <a class="brand brand-foot" translate="no" href="index.html" aria-label="%s">%s</a>
      <p class="foot-claim">%s</p>
    </div>
    <div class="foot-grid">
      <div>
        <h2 class="foot-h">%s</h2>
        <address>%s<br>%s<br>%s %s</address>
        <p>%s %s<br>%s %s<br>%s</p>
        <p>%s<br>%s</p>
      </div>
      <div><h2 class="foot-h">%s</h2>%s</div>
      <div><h2 class="foot-h">%s</h2>%s</div>
      <div><h2 class="foot-h">%s</h2>%s
        <div class="foot-chat">%s</div></div>
    </div>
    <div class="foot-base">
      <p>© %s %s</p>
      <p>%s</p>
    </div>
  </div>
</footer>""" % (esc(t("brand.aria")), logo("stapel", "logo logo-stack"), t("foot.claim"),
                 t("foot.h_praxis"), P["praxis"], P["strasse"], P["plz"], P["ort"],
                 t("telefon"), tel_link(), t("fax"), P["fax"], mail_link(), pr("sprechzeiten_lang"), pr("termine"),
                 t("foot.h_medizin"), ul(med), t("foot.h_aerztin"), ul(prax), t("foot.h_recht"), ul(recht), chat,
                 C.JAHR, P["praxis"], t("foot.notfall"))


def chat_launcher():
    if not C.CHAT_AKTIV:
        return ""
    return ('<button class="chat-launch" type="button" data-chat-open aria-haspopup="dialog">'
            '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.4">'
            '<path d="M4 5.5h16v10H9l-4 3.5v-3.5H4z" stroke-linejoin="round"/></svg>'
            '<span>%s</span></button>' % t("chat.launch"))


def intro():
    if _state["page"] != "index.html":
        return ""
    return '<div class="hm-intro" data-hm-intro aria-hidden="true"><video muted autoplay playsinline preload="auto" disablepictureinpicture tabindex="-1" src="assets/video/HM_Logo_Animation_3.mp4"></video></div>'


# ---------------------------------------------------------------------------
# Kopfbereich / SEO
# ---------------------------------------------------------------------------
def page_url(slug, sprache=None):
    s = sprache or lang()
    return C.DOMAIN + "/" + s.ordner + ("" if slug == "index.html" else slug)


def org_ld():
    d = {
        "@type": ["MedicalClinic", "Physician"],
        "@id": C.DOMAIN + "/#praxis",
        "name": P["praxis"],
        "url": C.DOMAIN + "/",
        "logo": C.DOMAIN + "/assets/logo/logo.svg",
        "image": C.DOMAIN + "/assets/img/stadt.jpg",
        "telephone": "+49 7221 3579543",
        "faxNumber": "+49 7221 3579544",
        "email": P["mail"],
        "address": {"@type": "PostalAddress", "streetAddress": P["strasse"], "postalCode": P["plz"],
                    "addressLocality": P["ort"], "addressCountry": "DE"},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                                       "opens": "09:00", "closes": "17:00"}],
        "medicalSpecialty": ["PrimaryCare"],
        "isAcceptingNewPatients": True,
        "paymentAccepted": t("ld.payment"),
        "areaServed": "Baden-Baden",
    }
    if P.get("geo"):
        d["geo"] = {"@type": "GeoCoordinates", "latitude": P["geo"][0], "longitude": P["geo"][1]}
    return d


# Schriften, die je Sprache vorgeladen werden (alles andere lädt der Browser nur bei Bedarf)
PRELOAD = {
    "latin": ["bodoni-moda-var.woff2", "jost-var.woff2"],
    "cyr": ["playfair-display-var-cyr.woff2", "jost-var-cyr.woff2"],
    "zh": [],   # nur Systemschriften
}


def _preload_set():
    c = lang().code
    return PRELOAD["cyr"] if c in ("uk", "ru") else PRELOAD["zh"] if c == "zh" else PRELOAD["latin"]


_ASSET_RE = re.compile(r'(\s(?:src|href|poster)=")((?:assets|downloads)/)')
_URL_RE = re.compile(r'url\((["\']?)assets/')


def relocate(html_text):
    """Asset-Pfade für Seiten in einem Sprachordner um eine Ebene anheben."""
    rel = lang().rel
    if not rel:
        return html_text
    html_text = _ASSET_RE.sub(lambda m: m.group(1) + rel + m.group(2), html_text)
    return _URL_RE.sub(lambda m: "url(" + m.group(1) + rel + "assets/", html_text)


def page(slug, title, desc, body, crumbs=None, faqs=None, extra_ld=None, body_cls="", noindex=False,
         og_img="assets/img/stadt.jpg", base=None, alternates=True, canonical=None):
    """alternates: hreflang-Verweise auf alle Sprachfassungen (nicht bei Seiten, die es
    nur deutsch gibt). canonical: abweichende kanonische Adresse (absolute URL)."""
    s = lang()
    if not title.strip() or not desc.strip():
        I._abbruch("Leerer SEO-Titel oder leere SEO-Beschreibung in %s%s" % (s.ordner, slug))
    url = page_url(slug)
    languages = [x.hreflang for x in I.SPRACHEN]
    graph = [org_ld(), {"@type": "WebSite", "@id": C.DOMAIN + "/#web", "url": C.DOMAIN + "/",
                        "name": P["praxis"], "inLanguage": languages},
             {"@type": "MedicalWebPage" if slug not in ("impressum.html", "datenschutz.html", "haftungsausschluss.html", "404.html") else "WebPage",
              "@id": url + "#seite", "url": url, "name": title, "description": desc,
              "inLanguage": s.hreflang,
              "isPartOf": {"@id": C.DOMAIN + "/#web"}, "about": {"@id": C.DOMAIN + "/#praxis"}}]
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n,
             "item": page_url(h)} for i, (h, n) in enumerate(crumbs)]})
    if faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer",
                                                               "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]})
    if extra_ld:
        graph += extra_ld
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=None)
    robots = "noindex, follow" if noindex else "index, follow"
    intro_setup = ("""<style>.hm-intro{display:none}.has-intro .hm-intro{display:flex;position:fixed;inset:0;z-index:300;align-items:center;justify-content:center;background:#f5f0e8;opacity:1;transition:opacity .35s ease-out}.has-intro .hm-intro video{display:block;width:min(760px,88vw);height:auto;max-height:100%;object-fit:contain}.has-intro .hm-intro.is-leaving{opacity:0;pointer-events:none}html.hm-lock{overflow:hidden}</style>
<script>(function(d,w){var h=d.documentElement;h.classList.add('js');try{if(w.sessionStorage.getItem('hm-intro-video')||w.matchMedia('(prefers-reduced-motion: reduce)').matches)return;w.sessionStorage.setItem('hm-intro-video','1')}catch(e){return}h.classList.add('has-intro','hm-lock');w.setTimeout(function(){h.classList.remove('has-intro','hm-lock')},4500)})(document,window)</script>"""
                   if slug == "index.html" else
                   '<script>document.documentElement.classList.add("js")</script>')
    canon = ""
    if canonical:
        canon = '<link rel="canonical" href="%s">\n' % canonical
    elif slug != "404.html":
        canon = '<link rel="canonical" href="%s">\n' % url
    alt_links = ""
    if alternates and slug != "404.html":
        alt_links = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (x.hreflang, page_url(slug, x))
                            for x in I.SPRACHEN)
        alt_links += '<link rel="alternate" hreflang="x-default" href="%s">\n' % page_url(slug, I.DE)
    og_alt = "".join('<meta property="og:locale:alternate" content="%s">\n' % x.og
                     for x in I.SPRACHEN if x is not s) if (alternates and slug != "404.html") else ""
    preload = "".join('<link rel="preload" href="assets/fonts/%s" as="font" type="font/woff2" crossorigin>\n' % f
                      for f in _preload_set())
    head = """<!doctype html>
<html lang="%s" data-palette="%s">
<head>
<meta charset="utf-8">
%s<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="%s">
%s%s<meta property="og:type" content="website">
<meta property="og:locale" content="%s">
%s<meta property="og:site_name" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s/%s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4F2ED">
<link rel="icon" href="assets/logo/favicon.svg" type="image/svg+xml">
%s<link rel="stylesheet" href="assets/css/main.css">
%s
<script type="application/ld+json">%s</script>
</head>""" % (s.hreflang, C.PALETTE, ('<base href="%s">\n' % base) if base else "", esc(title), esc(desc), robots,
               canon, alt_links, s.og, og_alt, esc(P["praxis"]), esc(title), esc(desc),
               url, C.DOMAIN, og_img, preload, intro_setup, ld.replace("</", "<\\/"))
    scripts = """<script src="assets/js/config.js"></script>
<script src="assets/js/lang/%s.js"></script>
<script src="assets/vendor/gsap.min.js" defer></script>
<script src="assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="assets/vendor/SplitText.min.js" defer></script>
%s<script src="assets/js/main.js" defer></script>
<script src="assets/js/motion.js" defer></script>""" % (s.code,
        '<script src="assets/vendor/MotionPathPlugin.min.js" defer></script>\n' if slug == "flugmedizin.html" else "")
    out = """%s
<body class="%s">
%s
%s
<main id="inhalt" tabindex="-1">
%s
</main>
%s
%s
%s
</body>
</html>
""" % (head, ("p-" + slug.replace(".html", "") + (" " + body_cls if body_cls else "")), intro(), header(slug),
       body, footer(), chat_launcher(), scripts)
    return relocate(out)


def begin_page(slug):
    _state["page"] = slug
    _state["rv"] = 0
    I.set_context("%s%s" % (lang().ordner, slug))


# ---------------------------------------------------------------------------
# Wiederkehrende Abschnitte
# ---------------------------------------------------------------------------
def phero(h1, lede, photo, cta=True, extra=""):
    """Kopf einer Unterseite: Titel, ein Satz, ein Knopf, Bild."""
    return """<section class="phero">
  <div class="wrap phero-in">
    <div class="phero-t">
      <h1 class="h1" data-split>%s</h1>
      <p class="lede">%s</p>
      %s%s
    </div>
    %s
  </div>
</section>""" % (h1, lede, ('<p class="phero-cta">%s</p>' % termin_btn()) if cta else "", extra,
                 img(photo, ratio="r-45", eager=True, sizes="(min-width: 64rem) 40vw, 100vw", reveal=False))


def abbinder(h2=None, text=None):
    return """<section class="sec sec-dark abb">
  <div class="wrap abb-in">
    <div class="abb-t">
      <h2 class="h2">%s</h2>
      <p>%s</p>
      <p class="abb-btns">%s</p>
    </div>
    <dl class="abb-d">
      <div><dt>%s</dt><dd>%s</dd></div>
      <div><dt>%s</dt><dd>%s<br>%s</dd></div>
      <div><dt>%s</dt><dd>%s<br>%s %s</dd></div>
    </dl>
  </div>
</section>""" % (h2 or t("abb.h2"), text or t("abb.text"), termin_btn(t("btn.termin"), "btn-light"),
                 t("telefon"), tel_link("lnk lnk-light"), t("sprechzeiten"), pr("sprechzeiten_lang"), pr("termine"),
                 t("anschrift"), P["strasse"], P["plz"], P["ort"])


def med_hinweis(text):
    return ('<section class="sec sec-tight"><div class="wrap"><aside class="frame med-note" aria-label="%s">'
            '<h2 class="h4">%s</h2><p>%s</p>'
            '<p>%s</p>'
            '</aside></div></section>' % (t("med.h"), t("med.h"), text, t("med.notfall")))
