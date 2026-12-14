# -*- coding: utf-8 -*-
"""Gemeinsame Vorlagen: Kopf, Navigation, Fuß, Logo, Bildplätze, SEO.
Jede Seite wird über page() zusammengesetzt, damit nichts auseinanderläuft."""
import html as _h
import json
import os
import struct

import config as C
import logo_paths as L

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
P = C.PRAXIS

# Gesammelte Bestätigungs-Vermerke (werden als Liste ausgegeben)
BESTAETIGEN = []


def esc(s):
    return _h.escape(s, quote=True)


# ---------------------------------------------------------------------------
# Kleine Bausteine
# ---------------------------------------------------------------------------
def todo(text="…"):
    """Sichtbarer Platzhalter für unbestätigte Angaben."""
    return '<span class="todo">【%s】</span>' % text


def confirm(page, text):
    """Nachweispflichtige Angabe: nur als HTML-Kommentar, nie im Seitentext."""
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
    return '<a class="%s" href="%s"%s><span>%s</span></a>' % (cls, href, attrs, label)


def termin_btn(label="Termin vereinbaren", kind=""):
    ext = ' rel="noopener" target="_blank"' if (C.TERMIN_ZIEL == "extern" and C.TERMIN_EXTERN_URL) else ""
    return btn(termin_href(), label, kind, ' data-booking="%s"%s' % (C.TERMIN_ZIEL, ext))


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
# ---------------------------------------------------------------------------
PHOTOS = {
    # schlüssel: (Alternativtext, Motiv)
    "gespraech":   ("Ärztliches Gespräch in der Praxis", "Sprechstunde, Gespräch am Schreibtisch"),
    "praxis-raum": ("Behandlungsraum der Praxis", "Praxis, Behandlungsraum"),
    "empfang":     ("Empfang der Praxis", "Praxis, Empfang"),
    "detail":      ("Detail der Praxisräume", "Praxis, Detail (Material, Licht)"),
    "labor":       ("Blutprobe im Labor", "Diagnostik, Labor"),
    "labor2":      ("Laborarbeitsplatz", "Diagnostik, Laborarbeitsplatz"),
    "mikrobiom":   ("Frische Lebensmittel auf einem Tisch", "Ernährung, frische Lebensmittel"),
    "ernaehrung":  ("Ausgewogene Mahlzeit", "Ernährung, Mahlzeit"),
    "mayr":        ("Frisches Gemüse", "Mayr-Medizin, Gemüse"),
    "kraeuter":    ("Getrocknete Heilkräuter", "Naturheilkunde, Kräuter"),
    "wasser":      ("Ruhige Wasseroberfläche", "Regulation, Wasser"),
    "haende":      ("Hände bei einer manuellen Untersuchung", "Osteopathie, Hände"),
    "akupunktur":  ("Akupunkturnadeln in sterilen Verpackungen", "Akupunktur, Nadeln und Behandlung"),
    "schmerz":     ("Ruhige Behandlungssituation", "Schmerzmedizin, Untersuchung"),
    "onko":        ("Mistelzweig", "Onkologie, Mistel"),
    "hormone":     ("Laborröhrchen für die Hormondiagnostik", "Hormonmedizin, Diagnostik"),
    "bewegung":    ("Spaziergang in der Natur", "Longevity, Bewegung"),
    "schlaf":      ("Ruhiger Rückzugsort mit Leinen", "Longevity, Schlaf und Regeneration"),
    "wald":        ("Lichtdurchfluteter Schwarzwald", "Natur, Schwarzwald"),
    "wald2":       ("Nebel über den Schwarzwaldhügeln", "Natur, Nebel"),
    "allee":       ("Lichtentaler Allee im Herbst", "Baden-Baden, Lichtentaler Allee"),
    "portrait":    ("Dr. Hildegard Muhle", "Porträt Dr. Muhle, hochformatig"),
    "portrait2":   ("Dr. Hildegard Muhle im Gespräch", "Porträt Dr. Muhle, querformatig"),
    "team1":       ("Mitarbeiterin der Praxis", "Team, Porträt 1"),
    "team2":       ("Mitarbeiterin der Praxis", "Team, Porträt 2"),
    "team3":       ("Mitarbeiterin der Praxis", "Team, Porträt 3"),
    "flug":        ("Flugzeug über den Wolken", "Flugmedizin, Wolken"),
    "cockpit":     ("Blick aus dem Cockpit", "Flugmedizin, Cockpit"),
    "fliegerarzt": ("Flugmedizinische Untersuchung", "Flugmedizin, Untersuchung (Sehtest o. ä.)"),
    "stadt":       ("Baden-Baden aus der Luft", "Baden-Baden, Luftbild"),
    "stadt2":      ("Blick über die Dächer von Baden-Baden", "Baden-Baden, Dächer"),
    "stadt3":      ("Baden-Baden zwischen den Schwarzwaldhügeln", "Baden-Baden, Lage"),
    "stadt4":      ("Baden-Baden mit Stiftskirche", "Baden-Baden, Stadt"),
    "hero-poster": ("", "Standbild aus dem Hero-Video"),
}

USED = {}           # schlüssel -> [seiten]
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
    alt, motif = PHOTOS[key]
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
    return ('<figure class="%s is-ph"%s role="img" aria-label="Bildplatzhalter: %s">'
            '<span class="ph" aria-hidden="true">'
            '<svg viewBox="0 0 24 18" fill="none" stroke="currentColor" stroke-width="1">'
            '<rect x=".5" y=".5" width="23" height="17" rx="1"/><circle cx="7" cy="6" r="1.8"/>'
            '<path d="M1 14.5 8 8l4.5 4L17 7.5l6 6.5"/></svg>'
            '<b>%s</b><code>assets/img/%s.jpg</code></span></figure>'
            % (klass + " is-ph" if False else klass, rv, esc(motif), esc(motif), key))


def band(key):
    """Ganzflächiges Bildband als Rhythmus."""
    return '<div class="band">%s</div>' % img(key, ratio="r-band", sizes="100vw")


# ---------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------
SCHWERPUNKTE = [
    ("ernaehrungsmedizin.html", "Ernährungs- & Mayr-Medizin"),
    ("hormonmedizin.html", "Hormon- & Stoffwechselmedizin"),
    ("schmerzmedizin.html", "Schmerzmedizin"),
    ("osteopathie.html", "Osteopathie & manuelle Medizin"),
    ("akupunktur-tcm.html", "Akupunktur & TCM"),
    ("integrative-onkologie.html", "Begleitende integrative Onkologie"),
]


def nav_items():
    items = [
        ("funktionelle-medizin.html", "Funktionelle Medizin"),
        ("longevity.html", "Longevity"),
        ("leistungen.html", "Leistungen"),
        ("ueber-mich.html", "Über mich"),
    ]
    if C.TEAM_SICHTBAR:
        items.append(("team.html", "Team"))
    items += [("flugmedizin.html", "Flugmedizin"), ("kontakt.html", "Kontakt")]
    return items


def _section_of(slug):
    if slug in dict(SCHWERPUNKTE):
        return "leistungen.html"
    return slug


def header(slug):
    cur = _section_of(slug)
    li = "".join('<li><a href="%s"%s>%s</a></li>'
                 % (h, ' aria-current="page"' if h == cur else "", t) for h, t in nav_items())
    sub = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == slug else "", t)
                  for h, t in SCHWERPUNKTE)
    return """<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="head" data-head>
  <div class="wrap head-in">
    <a class="brand" translate="no" href="index.html"><img class="logo logo-final" src="assets/logo/logo-final-nav.png" alt="Dr. Hildegard Muhle – Startseite" width="333" height="150"><img class="logo logo-final logo-final-hell" src="assets/logo/logo-final-nav-hell.png" alt="Dr. Hildegard Muhle – Startseite" width="333" height="150"></a>
    <nav class="nav" aria-label="Hauptnavigation"><ul>%s</ul></nav>
    <div class="head-act">
      %s
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" data-menu-open>
        <span class="menu-lines" aria-hidden="true"></span><span class="menu-label">Menü</span>
      </button>
    </div>
  </div>
  <div class="menu" id="menu" data-menu hidden>
    <div class="wrap menu-in">
      <nav aria-label="Menü"><ul class="menu-main">%s</ul>
        <p class="menu-sub-h">Schwerpunkte</p><ul class="menu-sub">%s</ul></nav>
      <div class="menu-foot">
        <p>%s<br>%s %s</p>
        <p>%s<br>%s</p>
        %s
      </div>
    </div>
  </div>
</header>""" % (li, termin_btn('Termin<span class="lg"> vereinbaren</span>', "btn-sm head-cta"), li, sub,
                P["strasse"], P["plz"], P["ort"], tel_link(), P["sprechzeiten"], termin_btn())


def footer():
    med = [("funktionelle-medizin.html", "Funktionelle Medizin"), ("longevity.html", "Longevity"),
           ("leistungen.html", "Alle Leistungen")] + SCHWERPUNKTE
    prax = [("ueber-mich.html", "Über mich")]
    if C.TEAM_SICHTBAR:
        prax.append(("team.html", "Team"))
    prax += [("flugmedizin.html", "Flugmedizin"), ("kontakt.html", "Kontakt und Anfahrt")]
    recht = [("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz"),
             ("haftungsausschluss.html", "Haftungsausschluss")]
    ul = lambda xs: "<ul>%s</ul>" % "".join('<li><a class="lnk" href="%s">%s</a></li>' % x for x in xs)
    chat = ""
    if C.CHAT_AKTIV:
        chat = ('<button class="btn btn-line-light btn-sm" type="button" data-chat-open>'
                '<span>Praxis-Assistent öffnen</span></button>')
    return """<footer class="foot" data-foot>
  <div class="wrap">
    <div class="foot-top">
      <a class="brand brand-foot" translate="no" href="index.html" aria-label="Dr. Hildegard Muhle, zur Startseite">%s</a>
      <p class="foot-claim">Privatpraxis für Funktionelle Medizin und Longevity in Baden-Baden.</p>
    </div>
    <div class="foot-grid">
      <div>
        <h2 class="foot-h">Praxis</h2>
        <address>%s<br>%s<br>%s %s</address>
        <p>Telefon %s<br>Fax %s<br>%s</p>
        <p>%s<br>%s</p>
      </div>
      <div><h2 class="foot-h">Medizin</h2>%s</div>
      <div><h2 class="foot-h">Praxis und Ärztin</h2>%s</div>
      <div><h2 class="foot-h">Rechtliches</h2>%s
        <div class="foot-chat">%s</div></div>
    </div>
    <div class="foot-base">
      <p>© %s %s</p>
      <p>Im Notfall: 112 · Ärztlicher Bereitschaftsdienst: 116117</p>
    </div>
  </div>
</footer>""" % (logo("stapel", "logo logo-stack"), P["praxis"], P["strasse"], P["plz"], P["ort"],
                 tel_link(), P["fax"], mail_link(), P["sprechzeiten_lang"], P["termine"],
                 ul(med), ul(prax), ul(recht), chat, C.JAHR, P["praxis"])


def chat_launcher():
    if not C.CHAT_AKTIV:
        return ""
    return ('<button class="chat-launch" type="button" data-chat-open aria-haspopup="dialog">'
            '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.4">'
            '<path d="M4 5.5h16v10H9l-4 3.5v-3.5H4z" stroke-linejoin="round"/></svg>'
            '<span>Praxis-Assistent</span></button>')


def intro():
    if _state["page"] != "index.html":
        return ""
    return '<div class="hm-intro is-wait" data-hm-intro aria-hidden="true"><svg viewBox="0 0 960 540" role="presentation" aria-hidden="true"><text x="444" y="330" text-anchor="end" class="hm-anim" style="font-family: \'Cormorant Garamond\', Garamond, serif; font-weight: 400; font-size: 232px; fill: #1e1a16; opacity: 0; animation: hm-in .34s ease-out .02s forwards;">H</text><text x="518" y="330" text-anchor="start" class="hm-anim" style="font-family: \'Cormorant Garamond\', Garamond, serif; font-weight: 400; font-size: 232px; fill: #1e1a16; opacity: 0; animation: hm-in .34s ease-out .2s forwards;">M</text><path class="hm-anim hm-draw" d="M 130 338 C 330 412 600 392 734 302 C 806 252 802 172 746 140" fill="none" stroke="#A68145" stroke-width="2.2" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" style="animation: hm-draw .82s cubic-bezier(.4,.05,.3,1) .3s forwards;"></path><g class="hm-plane" style="offset-path: path(\'M 130 338 C 330 412 600 392 734 302 C 806 252 802 172 746 140\'); offset-rotate: auto; offset-distance: 0%; opacity: 0; animation: hm-fly .82s cubic-bezier(.4,.05,.3,1) .3s forwards, hm-in .18s ease-out .3s forwards;"><path d="M 22 0 C 19 -1 16 -1.6 13 -2.2 L 6 -3 L -9 -20.5 L -11.5 -20 L -3 -5 L -12.5 -4.2 L -16 -11 L -18 -10.5 L -19.5 -3.6 L -22 -3 L -22 3 L -19.5 3.6 L -18 10.5 L -16 11 L -12.5 4.2 L -3 5 L -11.5 20 L -9 20.5 L 6 3 L 13 2.2 C 16 1.6 19 1 22 0 Z" transform="scale(0.72)" fill="#A68145"></path></g><g fill="none" stroke-linecap="round" transform="translate(480 258) scale(0.68) translate(-480 -252)"><path class="hm-anim hm-draw" d="M 452 342 C 506 338 510 318 480 312 C 450 306 446 286 480 280 C 514 274 514 252 480 246 C 446 240 446 217 480 211 C 504 206.5 508 192.5 495 187" stroke="#A68145" stroke-width="5.4" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" style="animation: hm-draw .62s ease-in-out .52s forwards;"></path><path class="hm-anim hm-draw" d="M 480 168 V 356" stroke="#A68145" stroke-width="4.6" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" style="animation: hm-draw .44s ease-in-out .42s forwards;"></path><g class="hm-anim" style="opacity: 0; animation: hm-in .26s ease-out .5s forwards;"><path d="M 480 168 V 162" stroke="#A68145" stroke-width="3"></path><ellipse cx="480" cy="155" rx="5.6" ry="7.2" fill="#A68145" stroke="none"></ellipse></g><path class="hm-anim" d="M 466 283 Q 480 280 494 277.2 M 466 214 Q 480 211 494 207.8" stroke="#A68145" stroke-width="5.4" style="opacity: 0; animation: hm-in .2s ease-out .96s forwards;"></path><g class="hm-anim" style="opacity: 0; animation: hm-in .22s ease-out 1.16s forwards;"><ellipse cx="503" cy="180" rx="11.4" ry="7" transform="rotate(-32 503 180)" fill="#A68145" stroke="none"></ellipse><circle cx="506" cy="176.4" r="1.5" fill="#f5f0e8" stroke="none"></circle><path d="M 511 174 L 520 164.6 M 520 164.6 L 526 167.2 M 520 164.6 L 522.2 158.6" stroke="#A68145" stroke-width="1.8"></path></g></g><text x="480" y="452" text-anchor="middle" class="hm-anim" style="font-family: \'Karla\', \'Helvetica Neue\', Helvetica, sans-serif; font-size: 25px; letter-spacing: .4em; fill: #8a857e; opacity: 0; animation: hm-in .42s ease-out 1s forwards;">DR. HILDEGARD MUHLE</text></svg></div>'


# ---------------------------------------------------------------------------
# Kopfbereich / SEO
# ---------------------------------------------------------------------------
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
        "paymentAccepted": "Privatliquidation nach GOÄ",
        "areaServed": "Baden-Baden",
    }
    if P.get("geo"):
        d["geo"] = {"@type": "GeoCoordinates", "latitude": P["geo"][0], "longitude": P["geo"][1]}
    return d


def page(slug, title, desc, body, crumbs=None, faqs=None, extra_ld=None, body_cls="", noindex=False,
         og_img="assets/img/stadt.jpg", base=None):
    assert len(title) < 65, "Titel zu lang: %s (%d)" % (title, len(title))
    assert 110 <= len(desc) <= 175, "Beschreibung %d Zeichen: %s" % (len(desc), slug)
    url = C.DOMAIN + "/" + ("" if slug == "index.html" else slug)
    graph = [org_ld(), {"@type": "WebSite", "@id": C.DOMAIN + "/#web", "url": C.DOMAIN + "/",
                        "name": P["praxis"], "inLanguage": "de-DE"},
             {"@type": "MedicalWebPage" if slug not in ("impressum.html", "datenschutz.html", "haftungsausschluss.html", "404.html") else "WebPage",
              "@id": url + "#seite", "url": url, "name": title, "description": desc, "inLanguage": "de-DE",
              "isPartOf": {"@id": C.DOMAIN + "/#web"}, "about": {"@id": C.DOMAIN + "/#praxis"}}]
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n,
             "item": C.DOMAIN + "/" + ("" if h == "index.html" else h)} for i, (h, n) in enumerate(crumbs)]})
    if faqs:
        import re
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer",
                                                               "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]})
    if extra_ld:
        graph += extra_ld
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=None)
    robots = "noindex, follow" if noindex else "index, follow"
    canonical = "" if noindex else '<link rel="canonical" href="%s">\n' % url
    intro_setup = ("""<script>(function(d,w){var h=d.documentElement;h.classList.add('js');try{if(w.localStorage.getItem('hm-intro-hm'))return;w.localStorage.setItem('hm-intro-hm','1')}catch(e){return}h.classList.add('has-intro');['cormorant-garamond-400-latin','karla-400-latin'].forEach(function(f){var l=d.createElement('link');l.rel='preload';l.as='font';l.type='font/woff2';l.crossOrigin='anonymous';l.href='assets/fonts/'+f+'.woff2';d.head.appendChild(l)});w.setTimeout(function(){h.classList.remove('has-intro')},8000)})(document,window)</script>"""
                   if slug == "index.html" else
                   '<script>document.documentElement.classList.add("js")</script>')
    head = """<!doctype html>
<html lang="de" data-palette="%s">
<head>
<meta charset="utf-8">
%s<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="%s">
%s<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s/%s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4F2ED">
<link rel="icon" href="assets/logo/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/bodoni-moda-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/jost-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/main.css">
%s
<script type="application/ld+json">%s</script>
</head>""" % (C.PALETTE, ('<base href="%s">\n' % base) if base else "", esc(title), esc(desc), robots, canonical, esc(P["praxis"]), esc(title), esc(desc),
               url, C.DOMAIN, og_img, intro_setup, ld.replace("</", "<\\/"))
    scripts = """<script src="assets/js/config.js"></script>
<script src="assets/vendor/gsap.min.js" defer></script>
<script src="assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="assets/vendor/SplitText.min.js" defer></script>
%s<script src="assets/js/main.js" defer></script>
<script src="assets/js/motion.js" defer></script>""" % (
        '<script src="assets/vendor/MotionPathPlugin.min.js" defer></script>\n' if slug == "flugmedizin.html" else "")
    return """%s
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


def begin_page(slug):
    _state["page"] = slug
    _state["rv"] = 0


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


def abbinder(h2="Ein Termin beginnt mit einem Gespräch.", text=None):
    text = text or ("Die Praxis vereinbart Termine telefonisch, per E-Mail oder über den Praxis-Assistenten. "
                    "Für das Erstgespräch wird ausreichend Zeit eingeplant.")
    return """<section class="sec sec-dark abb">
  <div class="wrap abb-in">
    <div class="abb-t">
      <h2 class="h2">%s</h2>
      <p>%s</p>
      <p class="abb-btns">%s</p>
    </div>
    <dl class="abb-d">
      <div><dt>Telefon</dt><dd>%s</dd></div>
      <div><dt>Sprechzeiten</dt><dd>%s<br>%s</dd></div>
      <div><dt>Anschrift</dt><dd>%s<br>%s %s</dd></div>
    </dl>
  </div>
</section>""" % (h2, text, termin_btn("Termin vereinbaren", "btn-light"), tel_link("lnk lnk-light"),
                 P["sprechzeiten_lang"], P["termine"], P["strasse"], P["plz"], P["ort"])


def med_hinweis(text):
    return ('<section class="sec sec-tight"><div class="wrap"><aside class="frame med-note" aria-label="Medizinischer Hinweis">'
            '<h2 class="h4">Medizinischer Hinweis</h2><p>%s</p>'
            '<p>Im Notfall rufen Sie 112. Den ärztlichen Bereitschaftsdienst erreichen Sie unter 116117.</p>'
            '</aside></div></section>' % text)
