---
description: Neue Stellen aus definierten Quellen finden, nach Fit und Chance ranken, in Notion anlegen
---

Finde neue passende Firmen und Rollen. Grundlage: Skill `bewerbung`, `profil/suche.md` (Ziel, Zielbranchen, Zielmix, Quellen, harte Grenzen, Ausschlüsse) und `profil/lebenslauf-master.md`. Notion-Tracker: data source aus `profil/config.json` (`notion_data_source_id`).

**Zielmix:** Suche gezielt dort, wo das Profil heraussticht (Zielbranchen und Domänenbezug aus `suche.md`). Erfahrungswert aus einem echten Suchlauf: Weniger sichtbare Firmen mit klarem Branchenbezug luden deutlich häufiger ein als bekannte Startups mit Tier-1-VCs. In der Shortlist sollen mindestens drei von fünf Treffern einen Chance-Score von 6 oder mehr haben. Hype-Firmen nicht ausschließen, aber als Stretch kennzeichnen.

**Quellen:** die in `suche.md` unter "Quellen" genannten, in dieser Reihenfolge. Fehlt die Liste, als Standard:
1. Jobboards mit Branchenfilter (join.com, LinkedIn, Indeed, StepStone, Berlin Startup Jobs, Munich Startup, YC Work at a Startup) für die Rollentypen aus `suche.md`.
2. Firmen mit frischer Finanzierungsrunde der letzten 6 bis 12 Monate in den Zielbranchen (Sifted, EU-Startups, Gründerszene, Dealroom).
3. Portfolios starker Frühphasen-VCs, dort bevorzugt die weniger bekannten Portfoliofirmen.
4. Für Konzerne und Beratungen: deren Karriereseiten, nicht VC-Listen.

**Zeitfenster:** Startfenster und harte Grenzen aus `suche.md`. Nennt die Anzeige einen festen Start oder ein Ende außerhalb der harten Grenzen, die Zeile direkt mit Status "Verworfen" und Begründung anlegen (verhindert Wiederfund), außer dieselbe Firma hat eine zweite Stelle mit passendem Start; dann diese anlegen. Startdatum aus der Anzeige selbst lesen (join.com: `employmentTerms.startDate` im Seitenquelltext) und in den Notizen nennen.

**Genauigkeit:** Erfinde nichts. Jede Finanzierungsangabe, jeder Investor und jedes Datum braucht eine Quelle, sonst weglassen. Zwei Fälle sauber trennen: (1) **bestätigte offene Stelle**, nur wenn die konkrete Ausschreibung gefunden wurde: direkter Link in "Link", exakter Titel in "Gefundene Rolle", Notiz "offene Stelle verifiziert"; (2) **Zielunternehmen ohne verifizierte Vakanz**: Rolle als inferierte Passung, "Gefundene Rolle" leer, Notiz "Zielunternehmen, Rolle inferiert, keine verifizierte offene Stelle" (Status dann "Keine Stelle" oder "Identifiziert", je nach `suche.md`). Keine URLs raten; als Link die tatsächlich geöffnete Quelle. Firmen-Existenz kurz gegenchecken.

Pro Fund: Firma, Stadt, Rolle, Stage, Sektor, Investoren, Quelle, Link, Fit-Score und Chance-Score (SKILL.md), beide in Notion.

Neue Einträge mit Status "Identifiziert", "Stadt" und "Hinzugefuegt am" = heute. **Keine Duplikate:** vorher prüfen, ob die Firma schon im Tracker steht. Zeilen mit Status "Verworfen" zählen als Duplikat; taucht eine verworfene Firma wieder auf, nur in der Shortlist erwähnen, falls sich der Grund nachweislich geändert hat.

Am Ende: Shortlist der Top 5 nach Fit und Chance (Fit, Chance, Kategorie) mit je einem Satz Begründung, markiert, welche eine verifizierte offene Stelle haben.

Argument (optional, z. B. Branche, Stadt oder VC): $ARGUMENTS
