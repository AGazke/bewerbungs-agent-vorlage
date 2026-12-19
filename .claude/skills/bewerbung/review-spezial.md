# Review Spezial (RS): Bewertungssystem mit Wert/Chance-Trennung

**Nur auf ausdrückliche Aufforderung** ("review spezial", `/review-spezial`). Ersetzt NICHT die 5x0-2-Rubrik in SKILL.md, die bei /rank und /apply gilt.

## Idee
Die Standard-Rubrik mischt zwei Fragen: "Wie viel bringt mir die Stelle?" und "Wie wahrscheinlich bekomme ich sie?". RS trennt sie:
- **Wert-Index W (0-5):** was die Stelle für Karriere und Entwicklung bringt, falls es klappt.
- **Chancen-Index C (0-5):** wie gut Profil und Differenzierung tragen (ohne Timing).
- **Erwartungswert E = W x C / 5** (0-5), dazu **RS-Score = E x 20** (0-100).
Damit lassen sich Stretch-Bewerbungen (hoher Wert, kleine Chance) von sicheren Mittelfeld-Bewerbungen unterscheiden, statt beides auf 7/10 zu mitteln.

## Dimensionen (je 0-5, ganze Punkte, jede mit Begründung)

### Wert (Gewicht in Klammern, Summe 13,5)
1. **Ownership (3):** eigene Verantwortung, Nähe zu Entscheidern. 0 = Zuarbeit/Assistenz; 3 = Projekte mit Leitung, aber zugeteilte Teile; 5 = eigener Bereich oder neue Einheit.
2. **Lernkurve und Mentoring (2,5):** 0 = niemand mit Erfahrung; 3 = erfahrene Leute ohne besonderen Track Record; 5 = Serien-Gründer mit Exit, Top-Pedigree, strukturiertes Feedback.
3. **Karriere-Signal und Optionswert (2):** wie stark die Station Türen öffnet. 0 = unbekannt; 3 = solide, regional bekannt; 5 = Tier-1-Investoren oder starke Marke.
4. **Explorationswert (2):** bringt die Station neue Evidenz für die Richtungsfrage aus `profil/suche.md`? 0 = Wiederholung bisheriger Stationen; 3 = neue Umgebung, ähnliche Tätigkeit; 5 = neue Funktion in neuem Umfeld.
5. **Momentum und Stabilität (1,5):** Funding, Traktion, Wachstum; Risiko, dass Firma oder Rolle während der Station kippt.
6. **Thema und Motivation (1,5):** Nähe zu den Zielthemen aus `profil/suche.md`. 5 = Kernthema plus eigener Beleg.
7. **Rahmen (1):** Ort, Dauer, Anschluss (Thesis, Werkstudent, Übernahme).

### Chance (Summe 3)
**Timing ist bewusst KEINE Dimension.** Startdatum und "ab sofort" fließen nicht in den Score ein, sondern stehen nur als Hinweis in der Einzelbewertung.
8. **Profil-Match (2):** Anforderungen der Anzeige gegen Belege. 0 = Kernanforderung fehlt; 3 = Kern gedeckt, Lücken offen benannt; 5 = fast jede Zeile mit [Z]-Beleg.
9. **Differenzierung im Feld (1):** eigener Spike (`profil/narrativ.md`) gegen erwartete Konkurrenz.

## Ausgabe
Pro Firma: Tabelle D1-D9 mit Ein-Satz-Begründung, W, C, E, RS-Score, Kategorie:
- **A (Priorität):** W >= 3,8 und C >= 3,0
- **Stretch:** W >= 3,8 und C < 3,0
- **Solide:** W < 3,8 und C >= 3,0
- **Nachrangig:** Rest
Gesamtliste nach E sortiert, danach 3 bis 5 Erkenntnisse für die weitere Suche. Unsichere Fakten markieren, nichts erfinden.

## Ablage
`bewerbungen/_review-spezial/<Datum>.md`. Nicht automatisch in Notion schreiben.
