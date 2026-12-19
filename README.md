# Bewerbungs-Agent

Ein Bewerbungssystem als Claude-Code-Projekt. Es findet Stellen, bewertet Fit **und** Chance, tailert CV und Anschreiben in DE und EN, prüft sie mechanisch und durch einen kritischen Reviewer, pflegt einen Tracker in Notion, erinnert an Follow-ups und bereitet Interviews vor.

Entstanden aus einem echten Suchlauf. Die Regeln in `SKILL.md` und `check.py` sind die übertragbaren Lehren daraus; alle persönlichen Daten sind entfernt.

## In 10 Minuten startklar

Voraussetzungen: [Claude Code](https://claude.com/claude-code) mit bezahltem Claude-Plan, ein Notion-Konto, Python 3.9+.

```bash
# 1. Repo anlegen: auf GitHub "Use this template" → eigenes privates Repo, dann
git clone <dein-repo> bewerbungs-agent && cd bewerbungs-agent

# 2. Claude Code starten
claude

# 3. Im Claude-Prompt
/setup
```

`/setup` führt durch alles Weitere: prüft Python-Pakete und LibreOffice, legt dein privates `profil/` an, liest deinen CV ein, baut einen Basis-CV, verbindet Notion und legt dort den Tracker an, und richtet auf Wunsch die Reminder ein. Details und Fehlerbehebung: [SETUP.md](SETUP.md).

## Bedienung

| Befehl | Was passiert |
|---|---|
| `/setup` | Einmalige Einrichtung (idempotent, darf wiederholt werden) |
| `/discover [Branche/Stadt]` | Neue Stellen finden, Fit und Chance vergeben, im Tracker anlegen |
| `/rank [Stelle oder Filter]` | Stellen bewerten (5 Dimensionen + Chance-Score), Empfehlung in Notion |
| `/apply <URL oder Text>` | Volle Bewerbung: Fragen vorab, CV + Anschreiben, `check.py`, Reviewer, Upload-Ordner, Tracker |
| `/followup <Firma>` | Nachfass-Mail als Entwurf |
| `/research <Firma>` | Firmendossier |
| `/interview <Firma>` | Interview-Leitfaden mit CV-Pitch, STAR-Stories, Rückfragen |
| `/status` | Wochenpflege: fällige Follow-ups, stille Bewerbungen, leere Messfelder, Kalibrierung |
| `/retro <Firma>` | Lehren aus einer Bewerbung festhalten (wenig, aber belastbar) |
| `/review-spezial` | Alternative 9-Dimensionen-Bewertung, nur auf Wunsch |

Typischer Wochenablauf: Montag kommen neue Stellen per Discovery-Routine in Notion → `/rank` → für die besten `/apply` → nach dem Einreichen bestätigen, damit der Status auf "Beworben" geht → Morgen-Check erinnert an Follow-ups → Freitag Wochen-Status.

## Wie es funktioniert

```
CLAUDE.md                        Projektregeln, von Claude bei jedem Start gelesen
.claude/skills/bewerbung/        Der Kern
  SKILL.md                         Rubrik (Fit, Chance), Tailoring-Prozess, Brief-Regeln
  konventionen.md                  DE/EN- und ATS-Konventionen
  check.py                         Mechanische Prüfung (Form, Floskeln, Echo, Länge, PDF)
  build_cv.py                      One-Page-CV aus profil/cv.json (docx + PDF)
  pdf_links.py, upload.py          Klickbare Links; Upload-Ordner gegen Verwechslungen
  tracker-schema.md                Notion-Schema
.claude/commands/                Die Slash-Befehle
.claude/agents/reviewer.md       Kritischer Zweitprüfer ("skeptischer Hiring Manager")
routinen/                        Prompt-Vorlagen für Cloud-Reminder (/schedule)
profil.beispiel/                 Fiktives Beispielprofil "Alex Muster"
profil/                          DEIN Profil (privat, per .gitignore nie im Repo)
bewerbungen/<Firma>/             Erzeugte Unterlagen (privat)
tools/leak_check.sh              Prüft vor dem Teilen auf persönliche Daten
```

**Prinzipien**
- **Nichts erfinden.** Jede Aussage muss in `profil/lebenslauf-master.md` stehen; Belege sind als [Z] (Zeugnis) oder [A] (eigene Angabe) markiert.
- **Mensch entscheidet.** Nichts mit deinem Namen wird automatisch versendet; Status "Beworben" erst nach deiner Bestätigung.
- **Fit ist nicht Chance.** Der Chance-Score (Timing, Feldstärke, Signal-Lücke, Domänenbezug) sagt Einladungen besser vorher als der Fit; nach je 10 Entscheidungen neu kalibrieren.
- **Lernendes System.** Fehler werden zu Regeln: persönliche in `profil/regeln.py`, allgemeine in `check.py`.

## Datenschutz

- Alles Persönliche liegt in `profil/`, `bewerbungen/`, `Dokumente/` und `.mcp.json`. Diese Pfade sowie alle `.docx`/`.pdf` sind per `.gitignore` ausgeschlossen.
- Notion läuft über OAuth, es liegt kein Token im Repo.
- Bevor du deine eigene Kopie mit anderen teilst: `tools/leak_check.sh ~/meine-denylist.txt` (siehe SETUP.md).
- Willst du dein Profil sichern, dann außerhalb dieses Repos (z. B. ein separates privates Repo oder verschlüsseltes Backup).

## Kosten

Claude Code läuft über deinen Claude-Plan. `/apply` mit Reviewer ist der teuerste Befehl; die Aufwandsstufen in SKILL.md (Schritt 2c) begrenzen die Reviewer-Runden nach Chance-Score. Cloud-Routinen zählen ebenfalls gegen das Kontingent.
