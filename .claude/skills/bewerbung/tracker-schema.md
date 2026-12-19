# Tracker-Schema (Notion-Datenbank "Bewerbungs-Tracker")

`/setup` legt die Datenbank mit genau diesem Schema über den Notion-MCP an (`notion-create-database`, Parameter `schema`). Alle Befehle verlassen sich auf diese Feldnamen. Feldnamen ohne Umlaute, weil sie in SQL-Abfragen als Spaltennamen auftauchen.

## DDL

```sql
CREATE TABLE (
  "Firma" TITLE,
  "Status" SELECT('Identifiziert':gray, 'Beworben':blue, 'Screen':yellow, 'Interview':orange, 'Angebot':green, 'Absage':red, 'Verworfen':brown, 'Keine Stelle':purple),
  "Rolle" RICH_TEXT COMMENT 'Rolle, wie sie zur Person passt (bei Zielunternehmen ohne Ausschreibung: inferiert)',
  "Gefundene Rolle" RICH_TEXT COMMENT 'Exakter Stellentitel einer verifizierten Ausschreibung, sonst leer',
  "Link" URL,
  "Stadt" RICH_TEXT,
  "Sprache" SELECT('DE':blue, 'EN':green),
  "Stage" SELECT('Seed':gray, 'Series A':blue, 'Series B':green, 'Series C+':purple, 'Konzern':brown, 'Beratung':orange, 'Sonstige':default),
  "Sektor" MULTI_SELECT('AI':purple, 'SaaS':blue, 'Logistik/SCM':green, 'Energie':yellow, 'Industrie':gray, 'Fintech':pink, 'Health':red, 'Consulting':brown),
  "Investoren" RICH_TEXT,
  "Quelle" RICH_TEXT,
  "Fit-Score" NUMBER COMMENT 'Fit 0-10 nach SKILL.md (5 Dimensionen je 0-2)',
  "Chance" NUMBER COMMENT 'Chance-Score 0-10 nach SKILL.md (Timing, Feldstaerke, Signal-Luecke, Domaenenbezug), getrennt vom Fit',
  "Hinzugefuegt am" DATE,
  "Gerankt am" DATE,
  "Bewerbungsdatum" DATE,
  "Follow-up faellig" DATE,
  "Naechster Schritt" RICH_TEXT,
  "Kontakt" RICH_TEXT,
  "Notizen" RICH_TEXT,
  "Bewerbungsweg" SELECT('Ashby':purple, 'join.com':blue, 'Greenhouse':green, 'Personio':yellow, 'Workday':gray, 'Konzernportal':gray, 'LinkedIn Easy Apply':blue, 'E-Mail':default, 'Sonstiges':default),
  "Start im Formular" DATE COMMENT 'Startdatum, das im Bewerbungsportal angegeben wurde',
  "Briefvariante" RICH_TEXT COMMENT 'Einstiegstyp (Firmenbezug, Personenbezug, Belegeinstieg), Wortzahl, Sprache, Aufwandsstufe',
  "Antwort nach Tagen" NUMBER COMMENT 'Tage von Einreichung bis erster Rueckmeldung, 0 = am selben Tag',
  "Hoechste Stufe" SELECT('Einladung':yellow, 'Gespraech':orange, 'Runde 2':purple, 'Angebot':green) COMMENT 'Weiteste erreichte Stufe, bleibt nach Absage stehen'
)
```

Die Optionen bei "Sektor" passt `/setup` an die Zielbranchen aus `profil/suche.md` an.

## Ansicht

Nach dem Anlegen eine Tabellenansicht "Aktiv" mit Filter "Status ist nicht Verworfen" und Sortierung "Follow-up faellig" aufsteigend anlegen (`notion-create-view`). Klappt das per MCP nicht, der Person die zwei Klicks in Notion beschreiben.

## Felder: wann wer schreibt

| Feld | Gesetzt von | Wann |
|---|---|---|
| Status "Identifiziert", Hinzugefuegt am, Quelle, Link | `/discover` | beim Anlegen |
| Fit-Score, Chance, Gerankt am, Naechster Schritt | `/rank`, `/apply` | bei der Bewertung |
| Status "Beworben", Bewerbungsdatum, Follow-up faellig (+7 Tage), Bewerbungsweg, Start im Formular, Briefvariante | `/apply` | **erst nach bestätigter Einreichung** |
| Antwort nach Tagen, Hoechste Stufe, Status Screen/Interview/Absage | `/status` oder manuell | bei der ersten Rückmeldung |
| Status "Verworfen" + Grund in Notizen | `/rank`, `/discover`, `/status` | Ausschluss nach `profil/suche.md` |
