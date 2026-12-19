# Setup im Detail

`/setup` erledigt fast alles automatisch. Diese Seite erklärt, was dabei passiert, und hilft, wenn etwas hakt.

## 1. Voraussetzungen

| Was | Wofür | Installation (macOS) | Linux |
|---|---|---|---|
| Claude Code + bezahlter Plan | alles | `curl -fsSL https://claude.ai/install.sh \| bash` | gleich |
| Python 3.9+ mit `python-docx`, `pypdf` | CV-Bau, Prüfung | `python3 -m pip install --user python-docx pypdf` | gleich |
| poppler (`pdftotext`) | Upload-Abgleich | `brew install poppler` | `sudo apt install poppler-utils` |
| LibreOffice | docx → PDF | `brew install --cask libreoffice` | `sudo apt install libreoffice` |
| Notion-Konto | Tracker | notion.so | |
| optional: Gmail-, Kalender-Connector in claude.ai | Antworten erkennen, Termine | claude.ai → Einstellungen → Connectors | |

Windows: über WSL wie Linux.

## 2. Eigenes Repo anlegen

1. Auf GitHub beim Vorlagen-Repo **"Use this template" → "Create a new repository"**, Sichtbarkeit **Private**. Das neue Repo startet ohne die Historie der Vorlage.
2. `git clone <url> bewerbungs-agent && cd bewerbungs-agent`
3. Optional, damit deine private Mail nicht in Commits steht: `git config user.email "<id>+<user>@users.noreply.github.com"` (GitHub → Settings → Emails).

Ohne GitHub: Ordner kopieren und `git init`.

## 3. `/setup` ausführen

```
claude
/setup
```

Ablauf: Voraussetzungen prüfen → `profil/` aus `profil.beispiel/` anlegen → Interview zur Suche (Startfenster, Grenzen, Orte, Zielbranchen, Ausschlüsse) → CV einlesen und in `lebenslauf-master.md`, `cv.json`, `erfolge.md` übertragen → Basis-CV bauen und prüfen → Notion verbinden und Tracker anlegen → Reminder einrichten.

**Danach unbedingt selbst gegenlesen:** `profil/lebenslauf-master.md` und `profil/erfolge.md`. Claude markiert Belege als [Z] (Zeugnis) oder [A] (eigene Angabe); diese Unterscheidung steuert, wie stark Formulierungen sein dürfen. Liegen Arbeitszeugnisse vor, in `Dokumente/` ablegen und Claude bitten, die Tätigkeitsbeschreibungen wörtlich zu übernehmen.

## 4. Notion

`/setup` kopiert `.mcp.json.example` nach `.mcp.json` (Notion-MCP über OAuth, kein Token im Klartext). Danach:
1. Claude Code beenden und neu starten (`claude`).
2. Den MCP-Server "notion" bestätigen; im Browser bei Notion einloggen und Zugriff erlauben.
3. `/setup` erneut ausführen. Es legt die Datenbank "Bewerbungs-Tracker" mit dem Schema aus `.claude/skills/bewerbung/tracker-schema.md` an und speichert die ID in `profil/config.json`.

Alternative zum Kopieren: `claude mcp add --transport http notion https://mcp.notion.com/mcp`.

Tipp: In Notion die Ansicht "Aktiv" (Status ist nicht Verworfen) als Standard nehmen. Verworfene Zeilen nie löschen, sie verhindern, dass Discovery dieselben Sackgassen wiederfindet.

## 5. Reminder (Cloud-Routinen)

Drei Vorlagen in `routinen/`:

| Routine | Standardzeit | Tut |
|---|---|---|
| `morgen-check.md` | werktags 8:00 | fällige Follow-ups, neue Antworten (Gmail), heutige Interviews |
| `discovery.md` | Montag 7:00 | neue Stellen nach Suchprofil, legt sie als "Identifiziert" an |
| `wochen-status.md` | Freitag 16:00 | Pipeline-Bericht, Überfälliges, Backlog, Kalibrierungshinweis |

`/setup` richtet sie über `/schedule` ein. Manuell: `/schedule` aufrufen, Prompt aus der Datei einfügen, Platzhalter `{{...}}` ersetzen. Verwalten (Liste, ändern, löschen) ebenfalls über `/schedule`.

Wichtig:
- Routinen laufen in der Cloud, **ohne Zugriff auf deine lokalen Dateien**. Sie lesen und schreiben nur Notion (und lesen Gmail, falls verbunden). Deshalb stehen die Suchkriterien im Discovery-Prompt selbst; bei Änderungen an `profil/suche.md` die Routine anpassen.
- Routinen ändern keinen Status von sich aus und versenden nichts.
- **Am Ende der Suche alle Routinen löschen**, sonst laufen sie weiter und verbrauchen Kontingent.

Ohne Routinen: `/status` einmal pro Woche selbst aufrufen; im Tracker nach "Follow-up faellig" sortieren.

## 6. Erste Schritte nach dem Setup

1. `/rank <URL einer Stelle>`: prüft Bewertung und Notion-Anbindung.
2. `/apply <URL>` für eine Stelle mit Fit >= 6. Achte auf die Haltepunkte: Fragen vorab, Freigabe, erst nach deiner Bestätigung "Beworben".
3. Im Portal **nur aus `bewerbungen/_upload/`** hochladen (`upload.py` füllt den Ordner direkt vor dem Einreichen).
4. Nach jeder Bewerbung `/retro`, nach ~10 Rückmeldungen `/status` mit Kalibrierung.

## 7. Anpassen

- **Rubrik, Prozess, Brief-Regeln:** `.claude/skills/bewerbung/SKILL.md`
- **Suchparameter:** `profil/suche.md` (nur dort, nicht in den Befehlen)
- **Persönliche Prüfregeln:** `profil/regeln.py` (Beispiele drin)
- **CV-Layout:** `LAYOUT` oben in `build_cv.py`
- **Brieflänge:** `BRIEF_MIN`/`BRIEF_MAX` in `check.py` und Schritt 4 in SKILL.md

## 8. Teilen, ohne Daten zu teilen

Willst du deine Kopie (mit eigenen Verbesserungen) weitergeben:
1. Denylist **außerhalb** des Repos anlegen, z. B. `~/denylist.txt`: Name, Mail, Telefon, LinkedIn-Handle, Arbeitgeber, Hochschule, alle Firmen aus `bewerbungen/`, Notion-IDs.
2. `tools/leak_check.sh ~/denylist.txt` muss "Keine Treffer" melden.
3. Optional Secrets-Scan: `brew install gitleaks && gitleaks detect --source .`
4. Bei Funden in der Git-Historie nicht umschreiben, sondern ein frisches Repo mit einem einzigen Commit anlegen (Historie-Umschreiben erreicht bestehende Klone und Forks nicht).

## 9. Fehlerbehebung

| Problem | Lösung |
|---|---|
| `/setup` unbekannt | Claude Code im Projektordner starten (dort liegt `.claude/commands/`). |
| Notion-Tools fehlen | Claude Code neu starten, MCP-Server bestätigen; `/mcp` zeigt den Status. |
| PDF wird nicht erzeugt | LibreOffice installiert? `build_cv.py` sucht `soffice` im PATH und unter `/Applications/LibreOffice.app`. |
| `check.py`: "LinkedIn-Link nicht klickbar" | `python3 .claude/skills/bewerbung/pdf_links.py <CV.pdf>`; `linkedin_anzeige` in `config.json` muss exakt dem Text im CV entsprechen. |
| `check.py` meldet viele "Zahl nicht in der Whitelist" | Korrekte Zahlen in `profil/regeln.py` unter `ERLAUBTE_ZAHLEN` eintragen. |
| `upload.py` findet keine PDFs | Dateinamen müssen `_<Ordnername>_` enthalten, z. B. `Alex_Muster_CV_Beispiel_EN.pdf` in `bewerbungen/Beispiel/`. |
| CV länger als eine Seite | Bullets in `cv.json` kürzen; `check.py` meldet die Seitenzahl als FAIL. |
