/* Erzeugt FREIGABE.md aus texte/de.ts.  Aufruf: npm run freigabe
   Achtung: überschreibt die Datei. Bereits gesetzte Häkchen bleiben erhalten, solange der Text gleich ist. */
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { de as t } from '../texte/de.ts';
import { GRUPPEN, LEISTUNGEN } from '../lib/leistungen.ts';

const ziel = new URL('../FREIGABE.md', import.meta.url);
const fertig = new Set(existsSync(ziel) ? [...readFileSync(ziel, 'utf8').matchAll(/^- \[x\] (.*)$/gim)].map((m) => m[1]) : []);
const aus: string[] = [];
let offen = 0;
const zeile = (wo: string, text: string) => {
  if (!text) return;
  const z = `**${wo}:** ${text.replace(/\n/g, ' ')}${text.includes('【') ? ' ⟵ **Angabe fehlt**' : ''}`;
  if (!fertig.has(z)) offen++;
  aus.push(`- [${fertig.has(z) ? 'x' : ' '}] ${z}`);
};
const kopf = (s: string) => aus.push('', `## ${s}`, '');
const unter = (s: string) => aus.push('', `### ${s}`, '');
const suche = (m: { titel: string; text: string }) => { zeile('Titel in der Suche', m.titel); zeile('Beschreibung in der Suche', m.text); };
const punkte = (wo: string, l: { titel: string; text: string }[]) => l.forEach((p) => zeile(`${wo}, ${p.titel}`, p.text));

kopf('Startseite (/)');
suche(t.meta.start);
zeile('Hero, Überschrift', t.start.hero.titel); zeile('Hero, Satz', t.start.hero.satz);
zeile('Kacheln, Überschrift', t.start.kacheln.titel);
zeile('Kachel Longevity', t.start.kacheln.longevity.satz); zeile('Kachel Orthopädie', t.start.kacheln.orthopaedie.satz);
t.start.sequenz.kapitel.forEach((k, i) => zeile(`Sequenz ${i + 1}, ${k.titel}`, k.satz));
zeile('Leistungen, Satz', t.start.leistungen.satz); zeile('Ärztin, Satz', t.start.aerztin.satz);
t.ueber.kern.forEach((k, i) => zeile(`Ärztin, Kernqualifikation ${i + 1}`, k));
zeile('Ablauf, Überschrift', t.start.ablauf.titel); punkte('Ablauf', t.start.ablauf.schritte);
zeile('Termin, Satz', t.start.termin.satz);

for (const [k, name, adresse] of [['longevity', 'Longevity', '/longevity'], ['orthopaedie', 'Orthopädie', '/orthopaedie'], ['funktionell', 'Funktionelle Medizin', '/funktionelle-medizin']] as const) {
  const s = t.schwerpunkt[k];
  kopf(`${name} (${adresse})`);
  if (k === 'orthopaedie') aus.push('> **Rechtlich prüfen:** „Orthopädie“ ist eine Gebietsbezeichnung. Dr. med. Muhle ist Fachärztin für Allgemeinmedizin. Die Seite sagt das in den Fragen offen.', '');
  suche(t.meta[k]); zeile('Satz', s.satz);
  s.fuerWen.forEach((x, i) => zeile(`Für wen ${i + 1}`, x));
  punkte('Ansatz', s.ansatz); punkte('Ablauf', s.ablauf); s.faq.forEach((f) => zeile(`Frage, ${f.f}`, f.a)); zeile('Hinweis', s.hinweis);
}

kopf('Leistungen (/leistungen, dazu Kacheln auf Startseite und Schwerpunktseiten)');
suche(t.meta.leistungen); zeile('Satz', t.leistungen.satz);
const namen = { longevity: 'Longevity', orthopaedie: 'Orthopädie', funktionell: 'Funktionelle Medizin' };
for (const g of GRUPPEN) { unter(namen[g]); LEISTUNGEN.filter((l) => l.gruppe === g).forEach((l) => { const x = t.leistungen.liste[l.id]; zeile(x.titel + (l.start ? ' (auch Startseite)' : ''), x.text); }); }

kopf('Über mich (/ueber-mich)');
suche(t.meta.ueber); zeile('Satz', t.ueber.satz); zeile('Haltung', t.ueber.haltung); punkte('Qualifikation', t.ueber.quali); punkte('Werdegang', t.ueber.weg);

kopf('Flugmedizin (/flugmedizin)');
suche(t.meta.flug); zeile('Satz', t.flug.satz); zeile('Klassen', t.flug.klassen.join(', ')); zeile('Anerkennung', t.flug.anerkennung);
punkte('Anlass', t.flug.anlass); punkte('Ablauf', t.flug.ablauf); zeile('Bitte mitbringen', t.flug.mit.join(', ')); zeile('Formulare', `${t.flug.formulare.join(', ')}. ${t.flug.stand}`);

kopf('Kontakt (/kontakt)');
suche(t.meta.kontakt); zeile('Satz', t.kontakt.satz); zeile('Sprechzeiten', `${t.kontakt.tage}, 09:00–17:00. ${t.kontakt.vereinbarung}`); zeile('Bus', t.kontakt.busText); zeile('Barrierefreiheit', t.kontakt.zugangText); zeile('Für wen', t.kontakt.patienten);
unter('Formular');
for (const [n, x] of Object.entries({ Hinweis: t.formular.hinweis, Einwilligung: t.formular.einwilligung, 'Nach dem Senden': t.formular.danke, Fehler: t.formular.fehler, 'Wenn abgeschaltet': t.formular.aus })) zeile(n, x);

kopf('Praxis-Assistent (Chat)');
zeile('Untertitel', t.chat.unter); t.chat.punkte.forEach((p, i) => zeile(`Hinweis ${i + 1}`, p)); zeile('Zustimmung', t.chat.ok); zeile('Begrüßung', t.chat.gruss); zeile('Ohne Verbindung', t.chat.aus); zeile('Fehler', t.chat.fehler);

kopf('Übergreifend');
zeile('Notfall', t.allgemein.notfall); zeile('Neben dem Doctolib-Knopf', t.allgemein.doctolibHinweis); zeile('Seite nicht gefunden', `${t.fehlt.titel} ${t.fehlt.satz}`);

kopf('Rechtstexte (Kanzlei)');
for (const x of ['**Impressum** geprüft und Platzhalter ergänzt (texte/recht.ts)', '**Datenschutz** geprüft und Platzhalter ergänzt (texte/recht.ts)', '**Mit [NEU] markierte Absätze** geprüft: Formular, Doctolib, Hosting, Assistent, Software']) { if (!fertig.has(x)) offen++; aus.push(`- [${fertig.has(x) ? 'x' : ' '}] ${x}`); }

kopf('Übersetzungen (Entwurf, muttersprachlich und medizinisch prüfen)');
for (const x of ['**Englisch** (texte/en.ts)', '**Französisch** (texte/fr.ts)', '**Ukrainisch** (texte/uk.ts)', '**Russisch** (texte/ru.ts)', '**Chinesisch** (texte/zh.ts)']) { if (!fertig.has(x)) offen++; aus.push(`- [${fertig.has(x) ? 'x' : ' '}] ${x}`); }

writeFileSync(ziel, `# Freigabe der Texte

**Alle Texte sind Entwurf.** Bitte jeden Punkt lesen und abhaken: \`[ ]\` wird zu \`[x]\`.
Änderungswünsche unter die Zeile schreiben und in \`texte/de.ts\` einarbeiten. Erst danach \`npm run freigabe\` starten, denn der Befehl schreibt diese Datei neu.
Ein Häkchen bleibt nur stehen, wenn der Text unverändert ist.

Angaben in 【…】 fehlen und müssen von der Praxis kommen.
${aus.join('\n')}
`);
console.log(`FREIGABE.md geschrieben, ${offen} Punkte offen`);
