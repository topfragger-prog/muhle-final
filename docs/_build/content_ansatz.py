# -*- coding: utf-8 -*-
"""Funktionelle Medizin (Ansatz) und Longevity. Texte: i18n-Schlüssel fm.*, lon.* und
SYSTEME, PRINZIPIEN, ABLAUF, SPEKTRUM, FAQ_HOME, LONGEVITY_*, FAQ_LONGEVITY."""
import vorlage as V
from vorlage import page, begin_page, img, band, details, confirm, abbinder, phero, med_hinweis, t


def _home():
    return ("index.html", t("crumb.home"))


def _rows(items, fmt="<li><h3>%s</h3><p>%s</p></li>"):
    return "".join(fmt % tuple(it) for it in items)


def funktionelle_medizin():
    slug = "funktionelle-medizin.html"
    begin_page(slug)
    prinz = _rows(t("PRINZIPIEN"))
    syst = "".join("<li><h3>%s</h3><p><span class=\"sub\">%s.</span> %s</p></li>" % tuple(s) for s in t("SYSTEME"))
    ablauf = "".join('<li><h3>%s</h3><p>%s</p><p class="tags">%s</p></li>' % (a, x, " · ".join(tags))
                     for a, x, tags in t("ABLAUF"))
    diag = "".join(details(a, "<p>%s</p>" % x) for a, x in t("SPEKTRUM")[0][1])
    faq_list = t("FAQ_HOME")
    faqs = "".join(details(q, a, cls="sub") for q, a in faq_list)
    grenzen = _rows(t("fm.grenzen"))
    body = """%s
<section class="sec sec-surface">
  <div class="wrap split rev">
    %s
    <div>
      <div class="sec-head"><h2 class="h2">%s</h2><p>%s</p></div>
      <ul class="rows">%s</ul>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div>
      <div class="sec-head"><h2 class="h2">%s</h2>
        <p>%s</p></div>
      <ul class="rows wide systems">%s</ul>
    </div>
    <div class="sticky">%s</div>
  </div>
</section>
%s
<section class="sec sec-surface">
  <div class="wrap split rev top">
    <div class="sticky">%s</div>
    <div>
      <div class="sec-head"><h2 class="h2">%s</h2><p>%s</p></div>
      <ol class="path">%s</ol>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div class="sec-head sticky">
      <h2 class="h2">%s</h2>
      <p>%s</p>
    </div>
    <div class="accs">%s</div>
  </div>
</section>
<section class="sec sec-dark">
  <div class="wrap split top">
    <div class="sec-head"><h2 class="h2">%s</h2>
      <p>%s</p></div>
    <ul class="rows">
      %s
    </ul>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div class="sec-head sticky"><h2 class="h2">%s</h2></div>
    <div class="accs">%s</div>
  </div>
</section>
%s""" % (phero(t("fm.h1"), t("fm.lede"), "gespraech"),
         img("detail", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"),
         t("fm.prinz_h"), t("fm.prinz_p"), prinz,
         t("fm.sys_h"), t("fm.sys_p"), syst, img("labor", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"),
         band("stadt3"),
         img("empfang", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"), t("fm.ablauf_h"), t("fm.ablauf_p"), ablauf,
         t("fm.diag_h"), t("fm.diag_p"), diag,
         t("fm.grenzen_h"), t("fm.grenzen_p"), grenzen.replace("</li><li>", "</li>\n      <li>"),
         t("faq_h"), faqs, abbinder())
    html = page(slug, t("fm.title"), t("fm.desc"),
                body, crumbs=[_home(), (slug, t("NAV")[slug])], faqs=faq_list)
    return (slug, html, {"prio": "0.9"})


def longevity():
    slug = "longevity.html"
    begin_page(slug)
    saeulen = "".join("<li><h3>%s</h3><p><span class=\"sub\">%s.</span> %s</p></li>" % tuple(s)
                      for s in t("LONGEVITY_SAEULEN"))
    messen = "".join('<div class="frame"><h3>%s</h3><p>%s</p></div>' % tuple(m) for m in t("LONGEVITY_MESSEN"))
    nicht = _rows(t("LONGEVITY_NICHT"))
    faq_list = t("FAQ_LONGEVITY")
    faqs = "".join(details(q, a, cls="sub") for q, a in faq_list)
    body = """%s
<section class="sec sec-surface">
  <div class="wrap split top">
    <div>
      <div class="sec-head"><h2 class="h2">%s</h2>
        <p>%s</p></div>
      <ul class="rows wide">%s</ul>
    </div>
    <div class="sticky">%s</div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">%s</h2>
      <p>%s</p></div>
    <div class="cols-2">%s</div>
  </div>
</section>
%s
<section class="sec sec-dark">
  <div class="wrap split top">
    <div class="sec-head"><h2 class="h2">%s</h2>
      <p>%s</p></div>
    <ul class="rows">%s</ul>
  </div>
</section>
<section class="sec">
  <div class="wrap split top">
    <div class="sec-head sticky"><h2 class="h2">%s</h2></div>
    <div class="accs">%s</div>
  </div>
</section>
%s
%s""" % (phero(t("lon.h1"), t("lon.lede"), "bewegung"),
         t("lon.saeulen_h"), t("lon.saeulen_p"), saeulen, img("schlaf", ratio="r-45", sizes="(min-width: 64rem) 40vw, 100vw"),
         t("lon.diag_h"), t("lon.diag_p"), messen, band("wald"),
         t("lon.abgr_h"), t("lon.abgr_p"), nicht, t("faq_h"), faqs,
         med_hinweis(t("lon.med")),
         abbinder())
    html = page(slug, t("lon.title"), t("lon.desc"),
                body, crumbs=[_home(), (slug, t("NAV")[slug])], faqs=faq_list)
    return (slug, html, {"prio": "0.9"})


def pages():
    return [funktionelle_medizin(), longevity()]
