# -*- coding: utf-8 -*-
"""Rechtsseiten (Vorlagen – vor dem Livegang juristisch prüfen) und 404.

Impressum, Datenschutz und Haftungsausschluss bleiben bis zur juristischen
Prüfung in allen Sprachfassungen deutsch (i18n-Schlüssel DE_ONLY_*). Die
Sprachfassungen unter /en/ usw. zeigen Kopf, Fuß und einen kurzen Hinweis in
ihrer Sprache, darunter den deutschen Text (lang="de").
Die 404-Seiten bleiben außerhalb des Suchindexes."""
import config as C
import i18n as I
import vorlage as V
from vorlage import page, begin_page, tel_link, mail_link, todo, confirm, t, is_de, lang

P = C.PRAXIS


def _home():
    return ("index.html", t("crumb.home"))


def _legal(h1, lede, inner):
    de = is_de()
    return """<section class="phero legal-hero">
  <div class="wrap">
    <h1 class="h1">%s</h1>
    <p class="lede">%s</p>
    %s
  </div>
</section>
<section class="sec">
  <div class="wrap"><div class="legal"%s>%s</div></div>
</section>""" % (h1, lede if de else t("recht.hinweis"),
                 t("DE_ONLY_vorlage") if de else t("DE_ONLY_vorlage").replace("<p ", '<p lang="de" ', 1),
                 "" if de else ' lang="de"', inner)


def _anschrift():
    return "%s<br>%s<br>%s %s" % (P["praxis"], P["strasse"], P["plz"], P["ort"])


def _legal_page(slug, key, inner):
    """Gemeinsamer Rahmen der drei Rechtsseiten."""
    title = t("recht." + key)
    body = _legal(title, t("DE_ONLY_%s_lede" % key), inner)
    return page(slug, t("recht.%s_title" % key), t("recht.%s_desc" % key), body,
                crumbs=[_home(), (slug, title)])


# ---------------------------------------------------------------------------
def impressum():
    slug = "impressum.html"
    begin_page(slug)
    inner = t("DE_ONLY_impressum") % (
        confirm(slug, "Impressum: Approbationsland, offizielle Kammerbezeichnung (ggf. Bezirksärztekammer Nordbaden, Sitz Karlsruhe) "
                      "und Anschrift, Aufsichtsbehörde, Berufshaftpflicht, USt-IdNr., Bildnachweise, Erklärung zur Verbraucherstreitbeilegung"),
        _anschrift(), tel_link(), P["fax"], mail_link(),
        todo("Anschrift der Kammer"), todo("Behörde und Anschrift"),
        todo("Name und Anschrift des Versicherers"), todo("Geltungsbereich, z. B. Deutschland"),
        todo("falls vorhanden"), P["name"],
        todo("Fotografinnen und Fotografen, Bildagenturen, Video Baden-Baden"))
    html = _legal_page(slug, "impressum", inner)
    return (slug, html, {"prio": "0.3", "freq": "yearly"})


# ---------------------------------------------------------------------------
def datenschutz():
    slug = "datenschutz.html"
    begin_page(slug)
    inner = t("DE_ONLY_datenschutz") % (
        confirm(slug, "Datenschutz: Hoster und AVV, Logfile-Löschfrist, Datenschutzbeauftragte Person, Backend-Hosting, "
                      "Anthropic-Vertragspartner und AVV, Drittlandgrundlage, Löschfristen Chat, SMTP-Anbieter, "
                      "Terminbuchung, Anschrift der Aufsichtsbehörde, Stand"),
        _anschrift(), tel_link(), mail_link(), todo("falls benannt: Name und Kontakt"),
        todo("Name und Anschrift des Hosters"), todo("Anzahl Tage"), todo("abgeschlossen am …"),
        todo("Hoster des Praxis-Servers"), todo("Vertragspartner und Anschrift"), todo("E-Mail-Anbieter"),
        todo("z. B. Angemessenheitsbeschluss / Standardvertragsklauseln – prüfen"),
        todo("Löschfrist"), todo("Aufbewahrung laut Vertrag"), todo("Löschfrist"),
        todo("abgeschlossen am …"),
        todo("Anbieter, falls eingeführt"),
        todo("Anschrift"), todo("MM/JJJJ"))
    html = _legal_page(slug, "datenschutz", inner)
    return (slug, html, {"prio": "0.3", "freq": "yearly"})


# ---------------------------------------------------------------------------
def haftung():
    slug = "haftungsausschluss.html"
    begin_page(slug)
    inner = t("DE_ONLY_haftung") % todo("Herausgeber der Formulare, z. B. Luftfahrt-Bundesamt")
    html = _legal_page(slug, "haftung", inner)
    return (slug, html, {"prio": "0.3", "freq": "yearly"})


# ---------------------------------------------------------------------------
def nf():
    begin_page("404.html")
    weitere = "".join('<li lang="%s"><a class="more" href="%s" hreflang="%s">%s</a></li>'
                      % (s.hreflang, V.lang_href("index.html", s), s.hreflang, I.t_in(s.code, "nf.sprache"))
                      for s in I.SPRACHEN if s is not lang())
    links = t("nf.links")
    body = """<section class="sec nf">
  <div class="wrap split">
    <div class="phero-t">
      <h1 class="h1">%s</h1>
      <p class="lede">%s</p>
      <ul class="rows nf-links">
        <li><a class="more" href="index.html">%s</a></li>
        <li><a class="more" href="leistungen.html">%s</a></li>
        <li><a class="more" href="kontakt.html">%s</a></li>
      </ul>
      <p>%s</p>
      <ul class="rows nf-links nf-lang">%s</ul>
    </div>
    %s
  </div>
</section>""" % (t("nf.h1"), t("nf.lede"), links[0], links[1], links[2], t("nf.anrufen", tel=tel_link()), weitere,
                 V.img("stadt2", ratio="r-43", reveal=False))
    html = page("404.html", t("nf.title"), t("nf.desc"), body, noindex=True, base="/" if is_de() else None)
    return ("404.html", html, {"noindex": True})


def pages():
    return [impressum(), datenschutz(), haftung(), nf()]
