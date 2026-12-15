# -*- coding: utf-8 -*-
"""
==========================================================================
 DIE EINE STELLE ZUM UMSTELLEN
==========================================================================
Alles, was sich vor oder nach dem Livegang ändern kann, steht hier.
Nach jeder Änderung einmal neu bauen:

    python3 _build/build.py

(im Ordner praxis-final ausführen; nur Python 3, keine Zusatzpakete)
==========================================================================
"""

# --------------------------------------------------------------------------
# Domain (Canonical, Open Graph, JSON-LD, sitemap.xml, robots.txt)
# --------------------------------------------------------------------------
DOMAIN = "https://www.drmuhle.com"

# --------------------------------------------------------------------------
# Team-Seite in Navigation und Fuß zeigen?
# False: Seite existiert (team.html), ist aber nirgends verlinkt und
#        für Suchmaschinen gesperrt (noindex, nicht in der Sitemap).
# --------------------------------------------------------------------------
TEAM_SICHTBAR = False

# --------------------------------------------------------------------------
# Ziel aller Knöpfe „Termin vereinbaren“
#   "kontakt"  -> kontakt.html#termin  (Voreinstellung)
#   "telefon"  -> ruft die Praxis an
#   "chat"     -> öffnet den Praxis-Assistenten (Terminwunsch per Chat)
#   "extern"   -> TERMIN_EXTERN_URL (z. B. Doctolib) – erst nach Freigabe!
# --------------------------------------------------------------------------
TERMIN_ZIEL = "extern"
TERMIN_EXTERN_URL = "https://www.doctolib.de/allgemeinmedizin/baden-baden/hildegard-muhle/booking/new-patient?specialityId=1286&pid=practice-717969&source=profile"

# --------------------------------------------------------------------------
# Praxis-Assistent (KI-Chat)
#   CHAT_AKTIV:     False blendet den Assistenten überall aus.
#   CHAT_ENDPOINT:  Adresse des praxis-backend (POST /chat), z. B.
#                   "https://chat.drmuhle.com/chat". Muss zur Einstellung
#                   CORS_ORIGIN im Backend passen. Leer = noch nicht
#                   verbunden: der Assistent öffnet sich, verweist aber
#                   auf Telefon und E-Mail und sendet nichts.
# --------------------------------------------------------------------------
CHAT_AKTIV = True
CHAT_ENDPOINT = ""

# --------------------------------------------------------------------------
# Farbvariante: "kurpark" (Standard), "stein" oder "nacht"
# (Werte stehen in assets/css/main.css unter [data-palette])
# --------------------------------------------------------------------------
PALETTE = "kurpark"

# --------------------------------------------------------------------------
# Praxis-Stammdaten
# --------------------------------------------------------------------------
PRAXIS = {
    "name": "Dr. med. Hildegard Muhle",
    "kurz": "Dr. Hildegard Muhle",
    "praxis": "Privatpraxis Dr. med. Hildegard Muhle",
    "strasse": "Ludwig-Wilhelm-Platz 7",
    "plz": "76530",
    "ort": "Baden-Baden",
    "tel": "07221 - 3 579 543",
    "tel_href": "+4972213579543",
    "fax": "07221 - 3 579 544",
    "mail": "praxis@drmuhle.com",
    "sprechzeiten": "Mo–Fr 09:00–17:00 Uhr",
    "sprechzeiten_lang": "Montag bis Freitag, 09:00 bis 17:00 Uhr",
    "termine": "Termine nach Vereinbarung",
    "abrechnung": "Reine Privatpraxis nach GOÄ: Privatversicherte, Beihilfeberechtigte und Selbstzahler.",
    "parken": [
        ("Parkhaus Augustaplatz", "Augustaplatz 3"),
        ("Parkhaus Lichtentaler Straße", "Lichtentaler Straße 41"),
    ],
    "geo": None,  # (Breite, Länge) erst eintragen, wenn geprüft – sonst nicht im JSON-LD
    "maps_query": "Ludwig-Wilhelm-Platz 7, 76530 Baden-Baden",
}

JAHR = "2026"
