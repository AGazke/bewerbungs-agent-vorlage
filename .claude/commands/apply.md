---
description: Volle Bewerbung erstellen (CV + Anschreiben, check.py, Reviewer, Upload, Tracker)
---

Erstelle eine vollständige, getailerte Bewerbung für die genannte Stelle (URL oder eingefügter Text). **Maßgeblich ist der Tailoring-Prozess im Skill `bewerbung` (SKILL.md, Schritte 1 bis 10).** Diese Datei wiederholt ihn nicht, sie legt nur die Haltepunkte fest.

Vorher `profil/suche.md` und `profil/config.json` lesen. Fehlt `profil/`, abbrechen und `/setup` vorschlagen.

Ablauf und Haltepunkte:
1. SKILL.md Schritte 1 bis 2c: Anzeige als `bewerbungen/<Firma>/anzeige.md` ablegen, Fit und Chance bewerten, Aufwandsstufe nennen. Bei Fit unter 6 stoppen und fragen, ob es sich lohnt.
2. **Haltepunkt Fragen:** offene Fragen gebündelt in einer Runde (SKILL.md 2b, Standardannahmen aus `suche.md` nicht erneut fragen), erst danach schreiben und PDFs bauen.
3. SKILL.md Schritte 3 bis 8: CV aus `bewerbungen/_basis/` bzw. `build_cv.py`, Anschreiben, PDF, `check.py`, Reviewer nach Aufwandsstufe, Keyword-Gap- und ATS-Risiko-Liste.
4. **Haltepunkt Freigabe:** Anschreiben und CV zur Freigabe zeigen, mit der Ausgabe von `upload.py` am Ende. Nichts automatisch versenden.
5. Notion (data source aus `profil/config.json`, Feld `notion_data_source_id`) nach SKILL.md 9. Firma noch nicht im Tracker: neue Zeile mit Stadt und "Gefundene Rolle" (exakter Stellentitel). **Status erst auf "Beworben", wenn die Einreichung bestätigt ist.**
6. SKILL.md 10 laufend: neue Belege, Korrekturen und Regeln sofort in `profil/` nachtragen.
7. Nach der Freigabe `/retro <Firma>` vorschlagen.

Stelle: $ARGUMENTS
