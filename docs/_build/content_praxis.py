# -*- coding: utf-8 -*-
"""Über mich, Team, Kontakt, Flugmedizin. Texte: i18n-Schlüssel ueber.*, team.*,
kontakt.*, map.*, flug.*"""
import os
import urllib.parse

import config as C
import logo_paths as L
import vorlage as V
from vorlage import (page, begin_page, img, band, details, confirm, abbinder, phero, todo, termin_btn,
                     tel_link, mail_link, esc, t, pr)

P = C.PRAXIS


def _home():
    return ("index.html", t("crumb.home"))


# ---------------------------------------------------------------------------
def ueber_mich():
    slug = "ueber-mich.html"
    begin_page(slug)
    st = "".join("<li><h3>%s</h3><p>%s</p></li>" % tuple(s) for s in t("ueber.stationen"))
    quali = "\n        ".join(('<li><p><strong>%s</strong><br>%s</p></li>' % (a, b)) if b else
                              ('<li><p><strong>%s</strong></p></li>' % a) for a, b in t("ueber.quali"))
    body = """%s
%s
<section class="sec sec-surface">
  <div class="wrap split rev">
    %s
    <div class="prose">
      <h2 class="h2">%s</h2>
      <p class="lede">%s</p>
      <p>%s</p>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div>
      <div class="sec-head"><h2 class="h2">%s</h2><p>%s</p></div>
      <ol class="path">%s</ol>
    </div>
    <div class="sticky">%s</div>
  </div>
</section>
%s
<section class="sec">
  <div class="wrap split">
    <div class="frame">
      <h2 class="h3">%s</h2>
      <ul class="rows quali-list">
        %s
      </ul>
    </div>
    %s
  </div>
</section>
%s""" % (
        confirm(slug, "Werdegang (Stationen, Funktionen, Zeiträume) und alle Qualifikationen: Facharzt Allgemeinmedizin, "
                      "Zusatzbezeichnungen, DAAO-Diplom, Kinderosteopathie, DÄGfA-B-Diplom"),
        phero(P["name"], t("ueber.lede"), "portrait"),
        img("portrait2", ratio="r-43"), t("ueber.haltung_h"), t("ueber.haltung_lede"), t("ueber.haltung_p"),
        t("ueber.werdegang_h"), t("ueber.werdegang_p"), st,
        img("stadt3", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"),
        band("allee"),
        t("ueber.quali_h"), quali,
        img("detail", ratio="r-43"),
        abbinder())
    ld = [{"@type": "Physician", "@id": C.DOMAIN + "/ueber-mich.html#aerztin", "name": P["name"],
           "medicalSpecialty": "PrimaryCare", "worksFor": {"@id": C.DOMAIN + "/#praxis"},
           "alumniOf": [{"@type": "CollegeOrUniversity", "name": "RWTH Aachen"},
                        {"@type": "CollegeOrUniversity", "name": "Ludwig-Maximilians-Universität München"}],
           "knowsAbout": list(t("ueber.knows"))}]
    html = page(slug, t("ueber.title"), t("ueber.desc"),
                body, crumbs=[_home(), (slug, t("NAV")[slug])], extra_ld=ld)
    return (slug, html, {"prio": "0.8"})


# ---------------------------------------------------------------------------
def team():
    slug = "team.html"
    begin_page(slug)
    members = ""
    for i in (1, 2, 3):
        members += """<article>
  %s
  <h3>%s</h3>
  <p>%s</p>
</article>""" % (img("team%d" % i, ratio="r-45", sizes="(min-width: 48rem) 30vw, 100vw"),
                 todo(t("team.name_platzhalter")), todo(t("team.rolle_platzhalter")))
    body = """%s
%s
<section class="sec sec-surface">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">%s</h2>
      <p>%s</p></div>
    <div class="team">%s</div>
  </div>
</section>
%s""" % (confirm(slug, "Team: Namen, Funktionen und Fotos der drei Mitarbeiterinnen; Einverständnis zur Veröffentlichung"),
         phero(t("team.h1"), t("team.lede"), "empfang"), t("team.h2"), t("team.p"),
         members, abbinder())
    html = page(slug, t("team.title"), t("team.desc"),
                body, crumbs=[_home(), (slug, t("NAV")[slug])], noindex=not C.TEAM_SICHTBAR)
    return (slug, html, {"noindex": not C.TEAM_SICHTBAR, "prio": "0.5"})


# ---------------------------------------------------------------------------
def map_box():
    q = P["maps_query"]
    ext = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q)
    return """<div class="map">
  <div class="map-c">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true"><path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>
    <p><strong>%s</strong></p>
    <p>%s</p>
    <a class="btn btn-line" href="%s" rel="noopener noreferrer" target="_blank"><span>%s</span><span class="sr-only">%s</span></a>
  </div>
</div>""" % (t("map.h"), t("map.p"), esc(ext), t("map.open"), t("extern_seite"))


def kontakt():
    slug = "kontakt.html"
    begin_page(slug)
    parken = "".join("<li><h3>%s</h3><p>%s</p></li>" % (n, t("kontakt.parken", adr=a)) for n, a in P["parken"])
    chat = ""
    if C.CHAT_AKTIV:
        chat = ('<li><h3>%s</h3><p>%s</p>'
                '<p><button class="btn btn-line btn-sm" type="button" data-chat-open><span>%s</span></button></p></li>'
                % (t("chat.launch"), t("kontakt.chat_p"), t("kontakt.chat_btn")))
    body = """%s
<section class="sec sec-surface" id="termin">
  <div class="wrap split top">
    <div>
      <h2 class="h2">%s</h2>
      <p class="lede termin-lede">%s</p>
      <ul class="rows termin-wege">
        <li><h3>%s</h3><p>%s</p><p class="small muted">%s</p></li>
        <li><h3>%s</h3><p>%s</p><p class="small muted">%s</p></li>
        %s
      </ul>
    </div>
    <div class="frame">
      <h2 class="h3">%s</h2>
      <dl class="contact-list">
        <div><dt>%s</dt><dd>%s<br>%s<br>%s %s</dd></div>
        <div><dt>%s</dt><dd>%s</dd></div>
        <div><dt>%s</dt><dd>%s</dd></div>
        <div><dt>%s</dt><dd>%s</dd></div>
        <div><dt>%s</dt><dd>%s<br>%s</dd></div>
        <div><dt>%s</dt><dd>%s</dd></div>
        <div><dt>%s</dt><dd class="small">%s</dd></div>
      </dl>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split">
    <div>
      <div class="sec-head"><h2 class="h2">%s</h2>
        <p>%s</p></div>
      <ul class="rows">
        %s
        <li><h3>%s</h3><p>%s</p></li>
        <li><h3>%s</h3><p>%s</p></li>
      </ul>
    </div>
    %s
  </div>
</section>
<section class="sec sec-tight">
  <div class="wrap">
    <aside class="frame med-note" aria-label="%s">
      <h2 class="h4">%s</h2>
      <p>%s</p>
    </aside>
  </div>
</section>
%s""" % (
        phero(t("kontakt.h1"), t("kontakt.lede", strasse=P["strasse"], plz=P["plz"], ort=P["ort"], termine=pr("termine")),
              "stadt4", cta=False),
        t("btn.termin"), t("kontakt.termin_lede", termine=pr("termine")),
        t("telefon"), tel_link(), pr("sprechzeiten_lang"),
        t("email"), mail_link(), t("kontakt.mail_hint"), chat,
        t("kontakt.praxis_h"),
        t("anschrift"), P["praxis"], P["strasse"], P["plz"], P["ort"], t("telefon"), tel_link(), t("fax"), P["fax"],
        t("email"), mail_link(),
        t("sprechzeiten"), pr("sprechzeiten_lang"), pr("termine"),
        t("kontakt.sprachen"), todo(t("kontakt.sprachen_platzhalter")),
        t("kontakt.abrechnung"), pr("abrechnung"),
        t("kontakt.anfahrt_h"), t("kontakt.anfahrt_p"),
        parken, t("kontakt.bus_h"), t("kontakt.bus_p"), t("kontakt.barriere_h"),
        todo(t("kontakt.barriere_platzhalter")), map_box(),
        t("kontakt.notfall_h"), t("kontakt.notfall_h"), t("kontakt.notfall_p"),
        band("stadt"))
    html = page(slug, t("kontakt.title"), t("kontakt.desc"),
                body, crumbs=[_home(), (slug, t("NAV")[slug])])
    return (slug, html, {"prio": "0.9"})


# ---------------------------------------------------------------------------
PLANE = L.PLANE
CLOUD = "M0 44 a22 22 0 0 1 34 -20 a30 30 0 0 1 56 -8 a20 20 0 0 1 34 14 h70"


def _sky():
    return """<div class="fm-sky" aria-hidden="true">
  <svg viewBox="0 0 1440 600" preserveAspectRatio="xMidYMid slice">
    <g data-cloud="2" transform="translate(1080 60) scale(1.2)"><path class="cloud" d="%s"/></g>
    <g data-cloud="1.5" transform="translate(760 470) scale(.8)"><path class="cloud" d="%s"/></g>
  </svg>
</div>""" % (CLOUD, CLOUD)


def _arc():
    d = "M40 300 C 200 300, 380 230, 556 70"
    return """<svg class="fm-arc" viewBox="0 0 600 340" aria-hidden="true">
  <path class="trail-ghost" d="%s"/>
  <path class="trail" id="fm-trail" d="%s"/>
  <circle class="dot" cx="40" cy="300" r="5"/>
  <text x="40" y="328">Baden-Baden</text>
  <g id="fm-plane" transform="translate(556 70) rotate(-42)"><path class="plane" d="%s" transform="scale(2.2)"/></g>
</svg>""" % (d, d, PLANE)


def _pdf_meta(name):
    return os.path.getsize(os.path.join(V.ROOT, "downloads", "flugmedizin", name)) // 1024


PDFS = ["antrag-tauglichkeitszeugnis.pdf", "mental-health-fragebogen-flugmedizin.pdf",
        "anleitung-augenaerztlicher-untersuchungsbericht.pdf"]


def flugmedizin():
    slug = "flugmedizin.html"
    begin_page(slug)
    klassen = "".join("<li>%s</li>" % k for k in t("flug.klassen"))
    u = "".join("<li><h3>%s</h3><p>%s</p></li>" % tuple(x) for x in t("flug.unters"))
    st = "".join('<li><span class="wp" aria-hidden="true"></span><h3>%s</h3><p>%s</p></li>' % tuple(s)
                 for s in t("flug.steps"))
    sprache = t("flug.pdf_sprache")
    passes = "".join("""<a class="pass" href="downloads/flugmedizin/%s" target="_blank" rel="noopener"%s>
  <span class="pass-top"><span class="k">%s</span><b>%s</b><span class="small muted">PDF · %s · %d KB%s</span></span>
  <span class="pass-bot"><span>%s</span><span class="dl">%s<span class="sr-only">%s</span></span></span>
</a>""" % (f, ' hreflang="de"' if sprache else "", k, ti, pg, _pdf_meta(f), (" · " + sprache) if sprache else "",
           t("flug.stand", datum=todo(t("flug.datum_platzhalter"))), t("flug.oeffnen"), t("flug.pdf_neu"))
                     for f, (k, ti, pg) in zip(PDFS, t("flug.downloads")))
    faq_list = t("flug.faqs")
    faq_html = "".join(details(q, "<p>%s</p>" % a, cls="sub") for q, a in faq_list)
    shield = ('<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true">'
              '<path d="M20 4 34 9v10c0 9-6 15-14 17C12 34 6 28 6 19V9z"/><path d="M11 20h18M20 14l4 6-4 6"/></svg>')
    body = """%s
<section class="phero fm-hero">
  %s
  <div class="wrap phero-in">
    <div class="phero-t">
      <svg class="fm-cloud-side" data-cloud="1" viewBox="-2 -6 198 52" aria-hidden="true" focusable="false"><path class="cloud" d="%s"/></svg>
      <h1 class="h1" data-split>%s</h1>
      <p class="lede">%s</p>
      <ul class="classes" aria-label="%s">%s</ul>
      <div class="trust">%s<p><strong>%s</strong><br>%s %s</p></div>
      <p class="phero-cta">%s</p>
    </div>
    %s
  </div>
</section>
<section class="sec sec-surface">
  <div class="wrap split rev">
    %s
    <div>
      <div class="sec-head"><h2 class="h2">%s</h2>
        <p>%s</p></div>
      <ul class="rows wide">%s</ul>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">%s</h2><p>%s</p></div>
    <div class="route-wrap" data-route>
      <svg class="route" aria-hidden="true" style="visibility:hidden"><path class="rline"/><g class="plane"><path d="%s" transform="scale(1.8)"/></g></svg>
      <ol class="steps">%s</ol>
    </div>
  </div>
</section>
%s
<section class="sec sec-surface">
  <div class="wrap">
    <div class="split top">
      <div class="frame">
        <h2 class="h3">%s</h2>
        <ul class="bul">%s</ul>
      </div>
      <div>
        <h2 class="h3 dl-h">%s</h2>
        <div class="passes">%s</div>
      </div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div class="sec-head sticky"><h2 class="h2">%s</h2></div>
    <div class="accs faq-fm">%s</div>
  </div>
</section>
%s""" % (
        confirm(slug, "Flugmedizin: AME-Anerkennung beim LBA (Nummer, Umfang), untersuchte Klassen (1, 2, LAPL, Kabinenpersonal), "
                      "Stand der drei Formulare, Angebot Reisemedizin und offizielle Gelbfieberimpfstelle"),
        _sky(), CLOUD, t("flug.h1"), t("flug.lede"), t("flug.klassen_aria"), klassen, shield, t("flug.trust_h"), t("flug.trust_p"),
        t("flug.ame_platzhalter"), termin_btn(), _arc(),
        img("cockpit", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"), t("flug.unt_h"), t("flug.unt_p"), u,
        t("flug.ablauf_h"), t("flug.ablauf_p"), PLANE, st,
        band("flug"),
        t("flug.mitbringen_h"), "".join("<li>%s</li>" % x for x in t("flug.unterlagen")), t("flug.formulare_h"), passes,
        t("faq_h"), faq_html,
        abbinder(t("flug.abb_h2"), t("flug.abb_text")))
    html = page(slug, t("flug.title"), t("flug.desc"),
                body, crumbs=[_home(), (slug, t("NAV")[slug])], faqs=faq_list,
                og_img="assets/img/%s.jpg" % ("flug" if V.has_img("flug") else "stadt"))
    return (slug, html, {"prio": "0.8"})


def pages():
    return [ueber_mich(), team(), kontakt(), flugmedizin()]
