# praxis-glass

Website der Privatpraxis Dr. med. Hildegard Muhle, Baden-Baden. Next.js (App Router), TypeScript, Framer Motion, CSS Modules.
Alle Seiten sind statisch. Einzige Server-Funktion ist der Versand des Kontaktformulars (`app/api/kontakt`).

**Stand: Entwurf.** Vor dem Livegang sind die Punkte unter „Vor dem Livegang“ nötig.

## Start

Voraussetzung: Node.js ab 22.18.

```bash
cd praxis-glass
npm install
npm run dev          # http://localhost:3000
```

| Befehl | Zweck |
|---|---|
| `npm run build`, `npm start` | Fassung für den Betrieb bauen und lokal starten |
| `npm run typecheck` | Typen prüfen |
| `npm run freigabe` | `FREIGABE.md` aus `texte/de.ts` neu schreiben |
| `npm run pruefung` | Browserprüfung gegen eine laufende Website, siehe unten |

## Umgebungsvariablen

Vorlage ist `.env.example`. Lokal nach `.env.local` kopieren, diese Datei wird nicht eingecheckt.

| Variable | Zweck | Ohne Wert |
|---|---|---|
| `NEXT_PUBLIC_SITE_URL` | Öffentliche Adresse für Canonical, hreflang, Sitemap | `https://www.drmuhle.com` |
| `NEXT_PUBLIC_CHAT_ENDPOINT` | Adresse des praxis-backend, z. B. `https://…/chat` | Chat verweist auf Telefon und Formular |
| `SMTP_HOST`, `SMTP_USER`, `SMTP_PASS` | Postausgang für das Formular | Formular ist abgeschaltet |
| `SMTP_PORT` | 587 (STARTTLS) oder 465 (TLS) | 587 |
| `KONTAKT_VON`, `KONTAKT_AN` | Absender und Empfänger | Formular ist abgeschaltet |

Die Seiten sind statisch. **Nach jeder Änderung an einer Variable muss neu gebaut werden** (Vercel: Redeploy).
`NEXT_PUBLIC_…` ist öffentlich sichtbar. Dort gehören keine Schlüssel hinein.

Der Chat sendet `POST { "messages": [{ "role": "user", "content": "…" }], "lang": "de" }` und erwartet `{ "reply": "…" }`.
Das Backend muss die Adresse der Website per CORS erlauben. `lang` ist neu gegenüber `praxis-final`; prüfen, ob das Backend das Feld annimmt.

## Auf Vercel veröffentlichen

1. Vercel: **Add New → Project**, Repository `muhle-final` wählen.
2. **Root Directory** auf `praxis-glass` stellen. Framework „Next.js“ wird erkannt, Befehle bleiben Standard.
3. Umgebungsvariablen eintragen.
4. **Deploy**, danach unter **Domains** die Domain verbinden.
5. In der Vercel Firewall eine Ratenbegrenzung für `/api/kontakt` anlegen. Die eingebaute Bremse (5 Nachrichten in 10 Minuten je IP) gilt nur je Server-Instanz.

Vorschau-Adressen von Vercel sind für Suchmaschinen gesperrt. Beim Verbinden der Domain ersetzt diese Website die bisherige; die alten `.html`-Adressen leiten weiter.

## Ändern

| Was | Wo |
|---|---|
| Texte | `texte/de.ts`, Übersetzungen daneben. Fehlt ein Eintrag, bricht der Build ab |
| Impressum, Datenschutz | `texte/recht.ts` |
| Adresse, Telefon, Zeiten, Doctolib | `lib/praxis.ts` |
| Leistungen: Gruppe, Reihenfolge, Startseite | `lib/leistungen.ts` (höchstens 8 mit `start: true`) |
| Farben, Schrift, Radien, Abstände | `app/globals.css`, oben |
| Glas: klar, mittel, dicht | `components/Glas.module.css` |
| Bilder, Videos, Porträt | `BILDER.md` |

## Prüfung

```bash
npm run build && npm start
npm run pruefung                                   # in einem zweiten Fenster
npm run pruefung -- menue chat                     # nur einzelne Teile
BASIS=http://localhost:3000 AKTIV=1 npm run pruefung   # wenn mit Formular und Chat gebaut
```

Braucht Playwright (`npm i --no-save playwright && npx playwright install chromium`). Es ist absichtlich keine feste Abhängigkeit.
Geprüft werden alle 60 Seiten in fünf Breiten, Links, Sprachen, Tastatur, Menü, Chat, Formular, Video, reduzierte Bewegung und Betrieb ohne JavaScript.

## Vor dem Livegang

1. `FREIGABE.md` abhaken, 【…】 ergänzen.
2. Impressum und Datenschutz juristisch prüfen, danach den Entwurfshinweis entfernen (`texte/*`, `recht.hinweis`).
3. Übersetzungen prüfen, danach `allgemein.entwurf` entfernen.
4. Quellen und Urheber der Pexels-Videos einmal abgleichen (`BILDER.md`).
5. Porträt einsetzen.
6. Auf einem echten iPhone in Safari ansehen.
