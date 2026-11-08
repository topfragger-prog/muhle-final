# -*- coding: utf-8 -*-
"""Rechtsseiten und 404."""
import config as C
import vorlage as V
from vorlage import page, begin_page, termin_btn, tel_link

P = C.PRAXIS


def nf():
    begin_page("404.html")
    body = """<section class="sec nf">
  <div class="wrap split">
    <div class="phero-t">
      <h1 class="h1">Diese Seite gibt es nicht.</h1>
      <p class="lede">Vielleicht wurde sie verschoben. Von hier aus geht es weiter.</p>
      <ul class="rows" style="width:100%%;max-width:32rem">
        <li><a class="more" href="index.html">Zur Startseite</a></li>
        <li><a class="more" href="leistungen.html">Leistungen</a></li>
        <li><a class="more" href="kontakt.html">Kontakt und Anfahrt</a></li>
      </ul>
      <p>Oder rufen Sie an: %s</p>
    </div>
    %s
  </div>
</section>""" % (tel_link(), V.img("stadt2", ratio="r-43", reveal=False))
    html = page("404.html", "Seite nicht gefunden | Privatpraxis Dr. Muhle",
                "Diese Adresse gibt es auf der Website der Privatpraxis Dr. Hildegard Muhle in Baden-Baden nicht. Hier geht es zur Startseite und zum Kontakt.",
                body, noindex=True)
    return ("404.html", html, {"noindex": True})


def pages():
    return [nf()]
