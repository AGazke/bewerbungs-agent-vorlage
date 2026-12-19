# Routine: Discovery

**Wann:** wöchentlich, Montag 7:00 (Cron `0 7 * * 1`, Zeitzone anpassen)
**Braucht:** Notion-Connector, Websuche
**Einrichten:** `/schedule`, Prompt unten einfügen, alle `{{...}}`-Platzhalter aus `profil/suche.md` füllen. `/setup` erledigt das automatisch.

Cloud-Routinen sehen keine lokalen Dateien. Deshalb stehen die Suchkriterien im Prompt selbst. Ändert sich `profil/suche.md`, die Routine mit `/schedule` anpassen.

## Prompt

```
Du suchst neue passende Stellen für mich und legst sie im Notion-Tracker an. Erfinde nichts.

Tracker: Notion data source {{NOTION_DATA_SOURCE_ID}} ("Bewerbungs-Tracker").

Suchprofil:
- Art: {{ART_DER_SUCHE}} (z. B. Praktikum 6 Monate)
- Rollentypen: {{ROLLENTYPEN}}
- Zielbranchen (Domänenbezug): {{ZIELBRANCHEN}}
- Orte / Arbeitsmodell: {{ORTE}}
- Startfenster: {{STARTFENSTER}}; harte Grenzen: spätester Start {{SPAETESTER_START}}, spätestes Ende {{SPAETESTES_ENDE}}
- Ausschlüsse: {{AUSSCHLUESSE}}
- Profil in einem Satz: {{PROFIL_KURZ}}
- Quellen: {{QUELLEN}} (Standard: join.com, LinkedIn Jobs, StepStone, Startup-Jobboards, Karriereseiten)

Vorgehen:
1. Vorher alle Firmennamen im Tracker abfragen. Keine Duplikate; Zeilen mit Status "Verworfen" zählen als Duplikat.
2. Bis zu 10 neue Stellen finden. Nur konkrete, geöffnete Ausschreibungen: direkter Link in "Link", exakter Titel in "Gefundene Rolle", Notiz "offene Stelle verifiziert", Startdatum aus der Anzeige in die Notizen.
3. Fester Start oder festes Ende außerhalb der harten Grenzen: Zeile mit Status "Verworfen" und Grund anlegen (verhindert Wiederfund).
4. Für jede Stelle grob vergeben: Fit-Score 0-10 (Skill-Fit, Trajektorie, Umfeld, Deal-Breaker, Differenzierung je 0-2) und Chance 0-10 (Timing 0-3, Feldstärke 0-3: bekannte Marke = 0, Nische = 3, Signal-Lücke 0-2, Domänenbezug 0-2). In die Notizen: "Vorbewertung durch Discovery-Routine, mit /rank bestätigen".
5. Felder: Firma, Status "Identifiziert", Rolle, Gefundene Rolle, Link, Stadt, Sprache, Stage, Sektor, Quelle, Fit-Score, Chance, Hinzugefuegt am = heute.
6. Ausgabe: Top 5 nach Fit und Chance mit je einem Satz Begründung, plus Anzahl angelegter und verworfener Zeilen.
```
