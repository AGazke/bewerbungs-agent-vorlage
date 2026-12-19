# Routine: Wochen-Status

**Wann:** Freitag 16:00 (Cron `0 16 * * 5`, Zeitzone anpassen)
**Braucht:** Notion-Connector
**Einrichten:** `/schedule`, Prompt unten einfügen, `{{NOTION_DATA_SOURCE_ID}}` ersetzen.

Lokal gibt es dasselbe ausführlicher als `/status` (füllt zusätzlich Messfelder aus den lokalen Bewerbungsordnern nach). Die Routine ist der Reminder, damit das nicht vergessen wird.

## Prompt

```
Wochenbericht zu meinem Bewerbungs-Tracker. Nur lesen und berichten, nichts ändern.

Tracker: Notion data source {{NOTION_DATA_SOURCE_ID}} ("Bewerbungs-Tracker").

1. Pipeline: Anzahl Zeilen je Status; neue Bewerbungen und neue Rückmeldungen dieser Woche.
2. Überfällig: Follow-up faellig vor heute (Status Beworben, Screen, Interview).
3. Still: Status Beworben, Bewerbungsdatum älter als 21 Tage. Vorschlag: als Absage verbuchen.
4. Backlog: Status Identifiziert, Hinzugefuegt am älter als 21 Tage. Vorschlag je Zeile: bewerben, beobachten, verwerfen.
5. Messfelder leer bei eingereichten Bewerbungen (Chance, Bewerbungsweg, Briefvariante, Antwort nach Tagen): Anzahl.
6. Kalibrierung: Anzahl entschiedener Fälle (Absage, Screen, Interview, Angebot). Ab 10 neuen seit der letzten Kalibrierung: Hinweis "lokal /status mit Kalibrierung ausführen".

Ausgabe kurz und tabellarisch, am Ende eine Liste "Nächste Woche tun" mit höchstens fünf Punkten.
```
