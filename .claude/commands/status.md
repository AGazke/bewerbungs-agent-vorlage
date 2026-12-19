---
description: Tracker-Pflege als Wochenroutine (Follow-ups, veraltete Status, Messfelder, Chance-Kalibrierung)
---

Prüfe den Notion-Tracker (data source aus `profil/config.json`, Schema in `.claude/skills/bewerbung/tracker-schema.md`) und bring ihn auf einen Stand, auf dem spätere Auswertungen Daten statt Vermutungen haben. Heute ist das Datum aus dem Kontext; alle Fristen relativ dazu.

## 1. Abfragen (eine Abfrage pro Block)
1. **Follow-up fällig:** Status Beworben, Screen oder Interview und "Follow-up faellig" am oder vor heute.
2. **Still ohne Antwort:** Status Beworben und Bewerbungsdatum mehr als 21 Tage zurück.
3. **Veraltete Prozessstatus:** Screen oder Interview ohne Bearbeitung seit mehr als 14 Tagen (Notizen und Naechster Schritt lesen).
4. **Messfelder leer:** Status Beworben bis Absage und "Chance", "Bewerbungsweg" oder "Briefvariante" leer; jenseits von Beworben zusätzlich "Antwort nach Tagen" leer.
5. **Backlog:** Status Identifiziert, "Hinzugefuegt am" mehr als 21 Tage zurück.
6. **Kalibrierung:** Anzahl entschiedener Fälle (Absage, Screen, Interview, Angebot). Letzter Stand steht in `profil/suche.md` unter "Kalibrierung".

## 2. Messfelder aus lokalen Daten nachfüllen
Leere Felder zuerst aus `bewerbungen/<Firma>/` ableiten, statt zu fragen:
- **Briefvariante:** Einstiegstyp (Firmenbezug, Personenbezug, generisch) aus dem ersten Satz, Wortzahl, Sprache, Aufwandsstufe.
- **Chance:** nach SKILL.md aus `anzeige.md` nachträglich vergeben und als "nachträglich vergeben am <Datum>" kennzeichnen (bei der Kalibrierung getrennt ausweisen, das Ergebnis war schon bekannt).
- **Bewerbungsweg:** aus Notizen oder Anzeige; sonst offen.
- **Antwort nach Tagen:** nur, wenn das Datum der Rückmeldung belegbar ist. Gmail (falls verbunden) nur lesend durchsuchen (Absender-Domain der Firma, Betreff mit Bewerbung/application), nichts senden, nichts labeln.

## 3. Vorschläge (eine Liste, gebündelt)
- **Follow-ups:** pro Firma eine Zeile (nachfassen, warten, abschreiben). Nachfassen nur, wenn ein Kanal existiert; Entwürfe über `/followup`, nie automatisch senden.
- **Still ohne Antwort:** Vorschlag Status "Absage" mit Notiz "still, keine Antwort nach X Tagen". Erst nach OK setzen.
- **Backlog:** pro Zeile bewerben, beobachten oder "Verworfen" (mit Grund). Verworfene Zeilen nie löschen.
- **Kalibrierung:** Seit dem letzten Stand mindestens 10 neue Entscheidungen, dann Kalibrierung vorschlagen (Schritt 5).

## 4. Umsetzen
- Nachgefüllte Messfelder aus Schritt 2 direkt schreiben (Datenpflege, keine Statusbehauptung).
- **Statusänderungen, Follow-up-Daten und Verwerfen nur nach OK.** "Beworben" setzt nur `/apply` nach bestätigter Einreichung.

## 5. Chance-Kalibrierung (nur wenn ausgelöst und gewünscht)
- Mittelwert C für Einladungen (Screen, Interview, Angebot) gegen Absagen, getrennt nach Startup und Konzern/Beratung. Nachträglich vergebene Werte getrennt.
- Pro Faktor (Timing, Feldstärke, Signal-Lücke, Domäne) prüfen, ob er Einladungen von Absagen trennt.
- Briefvariante gegen Ergebnis, soweit gefüllt.
- Ergebnis als neue "Kalibrierung" in `profil/suche.md` vorschlagen (Anzahl, Datum, Mittelwerte, Folgerungen). Nach OK eintragen.

## 6. Ausgabe im Chat
Kurz und tabellarisch: Follow-ups, still ohne Antwort, Backlog-Zahl, nachgefüllte Felder, Kalibrierungsstand. Danach die Vorschlagsliste zum Abhaken.

Filter (optional, z. B. eine Firma oder nur Follow-ups): $ARGUMENTS
