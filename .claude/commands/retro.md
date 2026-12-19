---
description: Bewerbungs-Retro am Ende von /apply. Haelt nur fest, was fuer kuenftige Bewerbungen wirklich etwas aendert
---

Analysiere die gerade abgeschlossene Bewerbung (Firma: $ARGUMENTS, sonst die zuletzt bearbeitete unter `bewerbungen/`) und halte fest, was künftige Bewerbungen verbessert. **Ziel ist wenig, aber Belastbares.** Eine Retro ohne neue Regel ist ein gutes Ergebnis.

## 1. Rohmaterial sammeln
- Verlauf dieser Session: Rückfragen, Antworten und Korrekturen der Person, Reviewer-Befunde je Runde, `check.py`-Funde (FAIL, WARN, Fehlalarme), manuelle Nacharbeiten.
- `bewerbungen/<Firma>/` (anzeige.md, dossier.md, Unterlagen).
- `bewerbungen/_retro/log.md` (frühere Beobachtungen mit Zählern; anlegen, falls nicht vorhanden).

## 2. Filter: Was ist eine Lehre?
Nur weiterverfolgen, wenn **alle** vier Fragen mit ja beantwortet sind:
1. **Real:** in dieser Bewerbung tatsächlich passiert und hat Zeit, eine Runde oder Qualität gekostet. Hypothesen zählen nicht.
2. **Übertragbar:** betrifft auch andere Firmen. Firmenspezifisches gehört ins Dossier oder in `profil/narrativ.md`.
3. **Neu:** steht noch nicht in SKILL.md, konventionen.md, `profil/` oder `check.py` (vorher grep). Steht es schon da und wurde trotzdem verletzt, ist die Lehre "Regel wird übersehen", und die Antwort ist eher eine `check.py`-Regel als ein weiterer Satz Text.
4. **Wirksam:** die Änderung hätte den Fehler verhindert oder deutlich früher sichtbar gemacht.

Alles andere ist höchstens eine **Beobachtung** oder entfällt.

## 3. Einsortieren (genau ein Ziel pro Lehre)
a) **Mechanisch prüfbar, persönlich** (betrifft einen eigenen Beleg, ein Zeugnis, eine Zahl) → `profil/regeln.py` (WARN oder FAIL, mit Vorfall und Datum im Kommentar).
b) **Mechanisch prüfbar, allgemein** (gilt für jede Person, z. B. eine Floskel) → `.claude/skills/bewerbung/check.py`. Danach `python3 .claude/skills/bewerbung/check.py --alle` laufen lassen, jede geänderte Zahl prüfen (echter Fund oder Fehlalarm), dann `--alle --snapshot`. FAIL nur für Fakten, Verbstufen, Form und ausdrückliche Vorgaben; Heuristiken als WARN.
c) **Fakt oder Formulierungsregel zu einem Beleg** → `profil/lebenslauf-master.md` bzw. `profil/erfolge.md`.
d) **Urteilsregel zum Prozess oder Brief** → `SKILL.md` an der passenden Schrittnummer (ein bis zwei Sätze, mit Herkunft). Nur wenn der Fehler real Kosten verursacht hat **oder** die Beobachtung im Log zum zweiten Mal auftaucht. Sonst als Beobachtung ins Log mit Zähler 1.
e) **Vorliebe zur Zusammenarbeit** → `profil/suche.md` unter "Arbeitsweise" (nur wenn die Person sie geäußert hat).

Bestehende Regeln lieber schärfen als neue danebenstellen. Eine Regel, die sich als falsch oder zu streng erwiesen hat, korrigieren oder löschen.

## 4. Umsetzen
- a), b), c) direkt umsetzen.
- d) und Änderungen an `CLAUDE.md` oder Befehlen: Liste zeigen und erst nach OK eintragen.
- Beobachtungen ins Log schreiben bzw. Zähler erhöhen. Bei Zähler 2 unter d) vorschlagen.

## 5. Ergebnis im Chat (kurz)
- **Übernommen:** je Lehre ein Satz, Ziel-Datei, Auslöser.
- **Zur Freigabe:** vorgeschlagene SKILL-/Befehls-Änderungen mit Wortlaut.
- **Nur beobachtet:** Log-Einträge mit Zähler.
- **Verworfen:** ein Halbsatz, warum.

## 6. Log-Format `bewerbungen/_retro/log.md`
Pro Retro ein Abschnitt `## <Firma> (<Datum>)` mit Zeilen `- [Status] Beobachtung (Auslöser) → Ziel`, Status = `übernommen`, `freigabe`, `beobachtet xN`, `verworfen`. Wiederkehrende Beobachtungen oben unter "Offene Beobachtungen" mit Zähler.
