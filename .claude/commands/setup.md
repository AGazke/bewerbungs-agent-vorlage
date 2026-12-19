---
description: Einmalige Einrichtung - Profil anlegen, Notion-Tracker erzeugen, Reminder einrichten
---

Richte den Bewerbungs-Agenten für die Person ein, die gerade davor sitzt. Der Befehl ist **idempotent**: Was schon erledigt ist (Profil vorhanden, Tracker-ID gesetzt), nur prüfen und überspringen. Kurz halten, in Schritten melden, was passiert. Sprache: Deutsch, außer die Person schreibt Englisch.

## 1. Voraussetzungen prüfen
Per Bash prüfen und das Ergebnis als kurze Liste zeigen:
- `python3 --version` (>= 3.9)
- `python3 -c "import docx, pypdf"` → fehlt etwas: `python3 -m pip install --user python-docx pypdf`
- `pdftotext -v` → fehlt: macOS `brew install poppler`, Linux `sudo apt install poppler-utils`
- LibreOffice: `which soffice` oder `/Applications/LibreOffice.app` → fehlt: macOS `brew install --cask libreoffice`, Linux `sudo apt install libreoffice`, oder https://www.libreoffice.org
Nichts selbst installieren, nur die Befehle nennen und fragen, ob die Person sie ausführen will (Vorschlag: mit `! <befehl>` direkt hier im Prompt). Fehlende Werkzeuge blockieren nur PDF-Bau und -Prüfung, nicht den Rest des Setups.

## 2. Profilordner anlegen
Existiert `profil/` nicht: `cp -R profil.beispiel profil`. Hinweis geben, dass `profil/` per `.gitignore` privat bleibt und nie committet wird.

## 3. Interview in einer Runde
Mit dem AskUserQuestion-Tool bzw. als eine gebündelte Liste fragen (mit sinnvollen Vorschlägen, wo möglich):
1. Name, E-Mail, Telefon (optional), LinkedIn-URL (optional), Wohnort für die Kontaktzeile.
2. Art der Suche: Praktikum, Werkstudent, Abschlussarbeit, Berufseinstieg, Jobwechsel.
3. Startfenster: frühester Start, Wunschdauer; **harte Grenzen** (spätester Start, spätestes Ende), falls es welche gibt.
4. Orte und Arbeitsmodell (vor Ort, hybrid, remote), Länder, Visum/Arbeitserlaubnis.
5. Sprachen für Bewerbungen (DE, EN).
6. Zielrichtungen: Rollentypen, Zielbranchen (für den Domänenbezug im Chance-Score), Unternehmenstypen (Startup, Mittelstand, Konzern, Beratung).
7. Ausschlüsse (Deal-Breaker), z. B. Branchen, die nicht infrage kommen.
8. Bevorzugte Quellen (Jobboards), falls bekannt.
Antworten in `profil/suche.md` und `profil/config.json` eintragen. Beispielwerte von "Alex Muster" vollständig ersetzen.

## 4. Lebenslauf einlesen
Fragen, wo der aktuelle CV liegt (Pfad zu PDF/DOCX oder eingefügter Text), und ob Arbeitszeugnisse vorliegen (Empfehlung: in `Dokumente/` ablegen, der Ordner ist privat).
- Text extrahieren (`pdftotext -layout` bzw. python-docx).
- Daraus `profil/lebenslauf-master.md` (vollständig, mit allen Details) und `profil/cv.json` (die Fassung für den One-Pager) erzeugen. Struktur wie in `profil.beispiel/`.
- Jede Aussage mit Nachweis als **[Z]**, jede ohne als **[A]** markieren; bei Zeugnissen den Wortlaut der Tätigkeitsbeschreibung übernehmen (wichtig für Verbstufen).
- `profil/erfolge.md` mit den 5 bis 10 stärksten quantifizierten Belegen vorbefüllen, `stories.md` und `narrativ.md` als Entwurf, klar als "Entwurf, bitte prüfen" markiert.
- **Nichts erfinden.** Unklare Punkte als Liste "Offene Fragen" ans Ende von `lebenslauf-master.md`.
- `profil/regeln.py`: Beispielregeln entfernen, `ERLAUBTE_ZAHLEN` mit den Zahlen aus `cv.json` füllen, `PFLICHTBELEGE` mit den 3 bis 5 stärksten Belegen.
Ergebnis kurz zusammenfassen und um Prüfung bitten.

## 5. Basis-CV bauen
`python3 .claude/skills/bewerbung/build_cv.py --sprache de` und `--sprache en` (je nach Sprachen aus Schritt 3) → `bewerbungen/_basis/`. Danach `python3 .claude/skills/bewerbung/check.py bewerbungen/_basis` und das Ergebnis zeigen. Layout-Wünsche (Schrift, Abstände) direkt in `build_cv.py` oben unter `LAYOUT` anpassen.

## 6. Notion-Tracker anlegen
1. Ist der Notion-MCP nicht verbunden (keine `notion-*`-Tools verfügbar): `cp .mcp.json.example .mcp.json`, dann erklären: Claude Code neu starten, den Server "notion" bestätigen, im Browser bei Notion einloggen und den Zugriff erlauben. Alternativ `claude mcp add --transport http notion https://mcp.notion.com/mcp`. Danach `/setup` erneut ausführen; die Schritte davor werden übersprungen.
2. Ist `notion_data_source_id` in `profil/config.json` schon gesetzt: per `notion-fetch` prüfen, dass die Datenbank existiert und die Felder aus `tracker-schema.md` hat. Fehlende Felder mit `notion-update-data-source` ergänzen. Fertig.
3. Sonst fragen, unter welcher Notion-Seite der Tracker liegen soll (Standard: privat auf Workspace-Ebene). Dann `notion-create-database` mit Titel "Bewerbungs-Tracker", Beschreibung "Pipeline-Tracker für die Jobsuche, gepflegt von Claude Code" und dem `schema` aus `.claude/skills/bewerbung/tracker-schema.md`; die Sektor-Optionen vorher an die Zielbranchen aus Schritt 3 anpassen (Optionsnamen ohne Komma).
4. Die zurückgegebene data source id (`collection://...`, nur die UUID) in `profil/config.json` als `notion_data_source_id` speichern, die URL der Datenbank als `notion_url`.
5. Ansicht "Aktiv" anlegen (Filter Status ist nicht Verworfen, Sortierung Follow-up faellig aufsteigend). Klappt das nicht, die zwei Klicks in Notion beschreiben.
6. Testzeile anlegen ("Testfirma", Status Identifiziert), lesen, wieder löschen. Ergebnis melden.

## 7. Reminder einrichten (optional, empfohlen)
Die Vorlagen in `routinen/` erklären und fragen, welche eingerichtet werden sollen:
- **Morgen-Check** (werktags 8 Uhr): fällige Follow-ups, neue Antworten in Gmail, heutige Interviews.
- **Discovery** (wöchentlich, Montag 7 Uhr): neue Stellen nach `profil/suche.md`.
- **Wochen-Status** (Freitag 16 Uhr): `/status` als Bericht.
Für jede gewählte Routine den Skill `schedule` aufrufen und den Text aus `routinen/<name>.md` (Abschnitt "Prompt") als Auftrag übergeben, Platzhalter `{{NOTION_DATA_SOURCE_ID}}` und Zeitzone ersetzen. Hinweis geben: Cloud-Routinen laufen ohne Zugriff auf lokale Dateien; sie lesen und schreiben nur Notion (und Gmail lesend, falls verbunden). Die Suchkriterien stehen deshalb in der Routine selbst; ändern sich `suche.md`-Eckdaten, die Routine anpassen. **Am Ende der Suche alle Routinen löschen.**
Steht `schedule` nicht zur Verfügung, als Fallback erklären: `/status` einmal pro Woche manuell, Follow-up-Daten im Tracker sortiert ansehen.

## 8. Abschluss
- `profil/config.json`: `"einrichtung_abgeschlossen": true`.
- Kurze Übersicht: was eingerichtet ist (Profil, Basis-CV, Tracker-Link, Routinen), was offen ist (offene Fragen aus Schritt 4, fehlende Werkzeuge).
- Nächste Schritte vorschlagen: (1) `profil/`-Dateien gegenlesen, (2) erste Stelle mit `/rank <URL>` testen, (3) `/discover`.
