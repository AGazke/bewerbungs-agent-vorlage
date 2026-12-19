---
name: bewerbung
description: Bewerbungs-Kern. Profil, Stimme, Bewertungsrubrik (Fit und Chance), Tailoring- und ATS-Regeln fuer CV und Anschreiben in DE und EN. Immer nutzen bei /apply, /rank, /discover, /followup, /interview.
---

# Bewerbungs-Skill

Der wiederverwendbare Kern. Persönliche Daten liegen ausschließlich in `profil/` im Projektroot. Für jede Aufgabe die passenden Dateien ziehen:

- `profil/suche.md` Ziel, Startfenster, harte Grenzen, Deal-Breaker, Zielbranchen, Standardannahmen. **Immer zuerst lesen.**
- `profil/lebenslauf-master.md` einzige Quelle für Fakten. Nichts behaupten, was hier nicht steht.
- `profil/erfolge.md` quantifizierte Belege für Anschreiben und Interview. **[Z]** = durch Zeugnis/Bescheinigung belegt, **[A]** = eigene Angabe ohne Nachweis (verwendbar, aber nie als "steht im Zeugnis" verkaufen). Korrigiert oder präzisiert die Person einen Beleg, **sofort hier und in `lebenslauf-master.md` nachtragen**.
- `profil/stories.md` Verhaltensbeispiele (STAR).
- `profil/narrativ.md` Positionierung, rote Linie.
- `konventionen.md` (dieser Ordner) DE/EN-Konventionen und ATS-Regeln.

## Fit-Bewertung (5 Dimensionen, je 0-2, Summe 0-10)

1. **Skill-Fit:** decken sich geforderte Fähigkeiten mit dem Profil.
2. **Trajektorie:** zahlt die Rolle auf die Ziele in `suche.md` ein (Ownership, Impact, Lernkurve).
3. **Kultur und Umfeld:** Stage, Team, Standort/Remote, Sprache.
4. **Motivation und Deal-Breaker:** passt es zum Ziel der Suche; harte Ausschlüsse aus `suche.md`.
   - **Das Startdatum ist erfahrungsgemäß häufiger Ablehnungsgrund als der Fit.** Im Ranking prüfen, ob die Firma sofort besetzen will; im Anschreiben das eigene Startdatum früh und ohne Entschuldigung nennen.
   - **Programme mit wählbarem Startfenster sind der Sweet Spot**, weil das größte Risiko entfällt. Höher gewichten.
   - **Ein zu früher Start kostet Punkte, killt die Stelle aber nicht:** Dimension 4 auf 0 oder 1, Risiko benennen. Ausnahme: Die Anzeige formuliert den Starttermin ausdrücklich als harte Anforderung.
   - **Harte Grenzen aus `suche.md`** (spätester Start, spätestes Ende, Mindest-/Höchstdauer): Nennt die Anzeige einen festen Start oder eine feste Dauer außerhalb, Stelle ohne Rückfrage auf "Verworfen", Begründung in die Notizen. Hat die Firma eine zweite Stelle mit passendem Start, diese vorschlagen.
   - **Ausschlusskriterien der Anzeige getrennt vom Fit prüfen:** Obergrenze an Vollzeit-Berufserfahrung, geforderte Immatrikulation, Pflichtpraktikum, Arbeitserlaubnis, Präsenzpflicht. Ein hoher Fit rettet keine Bewerbung, die ein formales Kriterium reißt.
5. **Differenzierung:** kann die Person sich hier glaubwürdig abheben (siehe `narrativ.md`).

Ausgabe immer: Score pro Dimension, Gesamtscore, ehrliche Stärken und Lücken. Bei Score unter 6 zur Rückfrage raten statt automatisch zu bewerben.

## Chance-Score (C, 0-10), getrennt vom Fit

Der Fit-Score misst, wie gut die Stelle passt, nicht wie wahrscheinlich die Person sie bekommt. In einem echten Suchlauf hatten Absagen im Schnitt einen *höheren* Fit als Einladungen; die Chance trennte besser. Deshalb wird C immer zusätzlich vergeben und in die Notion-Spalte "Chance" geschrieben. Fit und Chance nie zu einer Zahl verrechnen.

1. **Timing (0-3):** 3 = wählbares Startfenster oder ein Zeitraum, der das eigene Startfenster einschließt; 2 = kein Start genannt; 1 = "ab sofort", aber rollierend (mehrere Postings, Sammelausschreibung); 0 = "ab sofort/ASAP" bei einer Firma, die sofort besetzen will, ein konkretes früheres Datum oder ein fester Start nach dem spätesten Start aus `suche.md`. Hat die Firma mehrere passende Stellen, die Startfelder aller Anzeigen vergleichen (join.com liefert `employmentTerms.startDate` im Seitenquelltext).
2. **Feldstärke (0-3):** wie überlaufen die Stelle ist. 0 = bekannte Marke mit Tier-1-VCs, Top-Strategieberatung oder Strategie-/Inhouse-Consulting-Einheit eines Großkonzerns; 1 = bekannte Konzernberatung oder Scale-up mit viel Presse; 2 = solides Series A/B ohne Hype; 3 = Seed, Nische, regional, wenig sichtbare Anzeige.
3. **Signal-Lücke (0-2):** 0 = Anzeige verlangt als Muss Signale, die das Profil nicht hat (z. B. MBB, IB, VC, Gründererfahrung, Branchenerfahrung); 1 = als Wunsch; 2 = nichts davon.
4. **Domänenbezug (0-2):** 2 = ein eigener, belegter Bezug zu einer Zielbranche aus `suche.md` trägt den ersten Satz des Briefs; 1 = angrenzend; 0 = keiner.

**Lesart:** C 6 bis 10 hoch, 4 bis 5 mittel, 0 bis 3 niedrig. **Startwerte aus einem echten Suchlauf** (18 Entscheidungen): Einladungen im Schnitt C 6,5, Absagen C 3,8; weniger sichtbare Firmen mit klarem Branchenbezug luden deutlich häufiger ein als bekannte, VC-starke Startups, und Konzern-Strategieeinheiten waren härter, als das Raster zeigt. **Nach je 10 eigenen Entscheidungen neu kalibrieren**; `/status` zählt mit und stößt das an. Den eigenen Kalibrierungsstand in `profil/suche.md` unter "Kalibrierung" führen.

**Entscheidungsmatrix:** hoher Fit und hohe Chance = Priorität. Hoher Fit und niedrige Chance = Stretch, die Person entscheidet. Die Aufwandsstufe richtet sich nach C (Schritt 2c).

## Tailoring-Prozess (für /apply)

1. **Stelle einlesen, Sprache bestimmen** (konventionen.md). Hat die Person den Stellentext geliefert, ist **nur dieser Text** Quelle für Anforderungen; Web-Recherche nur für Firmenhintergrund. Volltext als `bewerbungen/<Firma>/anzeige.md` ablegen, erste Zeile `# <Firma>: <Stellentitel>`. **Immer gegen den Volltext arbeiten, nie gegen eine Zusammenfassung im Tracker** (sonst fehlen Anforderungen, und der passende Beleg bleibt ungenutzt).
2. **Fit und Chance bewerten.** Bei Fit unter 6 stoppen und nachfragen.
2b. **Offene Fragen gebündelt vorab klären, bevor irgendein PDF gebaut wird.** Alle Fragen zu Tätigkeiten, Motivation, Stelle in einer Runde stellen, Antworten in `lebenslauf-master.md`, `erfolge.md` bzw. `narrativ.md` vermerken, erst dann schreiben. Der Reviewer soll Formulierungen schärfen, keine Faktenlücken aufdecken, die man vorher hätte erfragen können.
   - **Standardannahmen NICHT erneut fragen:** stehen in `profil/suche.md` (Start, Dauer, Ort, Format, persönlicher Bezug, Kontakte). Abweichungen nennt die Person von sich aus.
   - **Ausnahme Eigenanteil:** Trägt ein [A]-Beleg den ersten Satz oder einen Kernabsatz, vorab klären, was davon allein und was im Team gebaut wurde, falls `erfolge.md` das offen lässt.
   - **Nur zu Projekten, Ideen und Motivation fragen, und dann mit eigenen Vorschlägen** ("Anker A oder B, ich empfehle A"), nicht als offene Frage. Fehlt eine Antwort, die eigene Empfehlung nehmen und als von Claude gesetzt vermerken.
   - **CV-Basis ist `bewerbungen/_basis/`** (erzeugt von `build_cv.py` aus `profil/cv.json`). Kompakt (rund 500 Wörter), Ergebnis vorn, Verfügbarkeit in der Headline. Ältere Firmen-CVs nicht als Basis nehmen, sie reißen neuere `check.py`-Regeln. **Brief-Basis** sind die Briefe, die zu Gesprächen geführt haben (in `narrativ.md` vermerken, sobald es welche gibt).
2c. **Aufwandsstufe nach Chance-Score** (die meisten Absagen kommen nach 0 bis 3 Tagen im Kurzscreening; drei Reviewer-Runden am Brief ändern daran nichts):
   - **C 6 bis 10:** voller Prozess, Firmendossier, **höchstens zwei Reviewer-Runden**. Runde 2 mit einem **frischen Reviewer** (neuer Agent, nicht fortsetzen), fokussiert auf die ersten 10 Sekunden: CV-Headline, erste Bullets, erste zwei Briefsätze, Firmenname im Text. Eine dritte Runde nur auf ausdrücklichen Wunsch (ein fortgesetzter Reviewer sieht ab Runde 3 kaum noch Neues, ein frischer schon).
   - **C 4 bis 5:** voller Prozess, eine Reviewer-Runde.
   - **C 0 bis 3 (Stretch):** Basis-CV mit angepasster Stadt und Reihenfolge, Brief mit neuem firmenspezifischem Einstieg und Firmenabsatz, Mittelteil aus dem nächstliegenden erfolgreichen Brief. Kein Reviewer, nur `check.py`. Vorher die Stufe nennen, die Person kann hochstufen.
3. **CV tailern:** Basis immer `bewerbungen/_basis/`. Kopieren bzw. `build_cv.py` mit Firmenparametern laufen lassen, Stadt, Bullet-Reihenfolge und rollenspezifische Zusätze anpassen. Bullets nur bewusst weglassen und das in `check_ok.txt` begründen (sonst gehen starke Belege beim Umbau still verloren). Nichts erfinden.
4. **Anschreiben schreiben:** Standard **fünf Absätze, rund 450 bis 530 Wörter, eine Seite**: (1) firmenspezifischer Einstieg plus Motivation, (2) und (3) Belege je Hälfte der Anzeige, (4) Lücke offen, (5) Ausbildung/Rang, Start, Rahmen, Gruß. Auch wenn die Anzeige "ein kurzer Absatz reicht" sagt, einen vollen Brief schreiben und die Frage der Anzeige als eigenen Absatz beantworten; nur wenn das Portal ein Format hart vorgibt (Zeichenlimit, Stichpunkte), diesem folgen.
   - **Der erste Satz trägt einen Bezug, der nur für diese Firma oder Person stimmt** (konkreter Produkt- oder Geschäftsmechanismus, eigener Branchenbezug). Briefe, die mit "I would like to join" o. ä. begannen, wurden im Suchlauf durchweg abgelehnt; `check.py` blockiert solche Einstiege.
   - **Themensatz und Brücke statt CV in Prosa:** Jeder Belegabsatz beginnt mit einem Satz, der eine Hälfte der Anzeige aufgreift, und endet mit einem Satz, der sagt, was die Belege für diese Rolle bedeuten. Der Firmenname steht im Brieftext, nicht nur in der Adresse.
   - **Lückenformel:** "X kenne ich als Y, noch nicht aus Sicht Z" statt Verneinung. Nie eine Fähigkeit verneinen, die der Einstieg gerade belegt, und kein "in den ersten Wochen aufholen".
   - **Lücke genau einmal**, in Absatz 4, nie schon im Einstieg; dort auch keine Distanz zum eigenen Ergebnis.
   - **Kein Firmenmodell zurückerklären:** Der Firmenbezug nennt einen Mechanismus beim Namen und dreht ihn auf den eigenen Beleg. Test: Gilt der Satz unverändert für den direkten Wettbewerber, ist er zu allgemein. Erklärt er der Firma ihr Geschäftsmodell, ist er anbiedernd.
   - **Keine unbelegten Lehrsätze als Brücke:** sagen, was man bei der Firma tun würde ("Das Prinzip würde ich auf ... übertragen"), nicht was man "seitdem immer tut", solange kein Beleg dahintersteht.
   - **Keine Studien oder Reports der Firma zitieren**, keine Zahlen aus Pressemitteilungen. Nüchtern bleiben.
   - **Nie anbieten, eigene Tools, Automatisierungen oder Arbeitsergebnisse vorzuführen** ("I'd be happy to show you"). Erklären ja, zeigen nein: Arbeitgeber-Ergebnisse sind meist nicht zeigbar, und das Angebot wirkt im Screening schwach.
   - **Thesis-Angebot:** Bietet die Anzeige Praktikum plus Abschlussarbeit an und passt das zu `suche.md`, im Schluss anbieten.
   - **Belegrotation:** Dieselben zwei, drei Standardbelege landen sonst in fast jedem Brief. Pro Brief höchstens zwei Standardbelege, den Rest passend zur Anzeige aus `erfolge.md`.
5. **PDF bauen** (docx → PDF mit LibreOffice, danach `pdf_links.py` für klickbare Links im CV).
6. **`python3 .claude/skills/bewerbung/check.py bewerbungen/<Firma>` und jeden FAIL beheben, bevor der Reviewer startet.** Jeden WARN prüfen, nicht blind übernehmen. Bestätigt sich ein WARN als Fehlalarm, die Regel schärfen statt sie zu ignorieren; bewusst akzeptierte WARNs in `bewerbungen/<Firma>/check_ok.txt`.
7. **Reviewer-Subagent** (`.claude/agents/reviewer.md`) nach Aufwandsstufe. Dem Reviewer den **Volltext der Anzeige** mitgeben. Nach dem Einarbeiten neu bauen und `check.py` erneut laufen lassen.
7b. **Ein Prüfdurchgang statt Schleifen:** Vor der Freigabe den Stand einfrieren, einmal komplett prüfen (Text, PDF, `check.py`), Befunde gebündelt zeigen, statt nach jeder Kleinigkeit neu zu bauen.
8. **Keyword-Gap-Liste und ATS-Risiko-Liste** ausgeben.
8b. **Upload vorbereiten, direkt vor dem Einreichen:** `python3 .claude/skills/bewerbung/upload.py bewerbungen/<Firma>` leert `bewerbungen/_upload/`, kopiert nur die PDFs dieser Firma hinein und stoppt, wenn das Anschreiben eine andere Firma im Kopf trägt oder die Zielfirma nicht nennt. Im Portal **nur aus `bewerbungen/_upload/`** hochladen (Dateinamen allein schützen nicht vor dem Hochladen der falschen Bewerbung). Mehrere Bewerbungen dürfen parallel vorbereitet werden, eingereicht wird eine nach der anderen. Die Freigabe-Nachricht endet immer mit der Ausgabe von `upload.py`.
9. **Ablegen und Tracker:** Status erst auf "Beworben" setzen, **wenn die Person die Einreichung bestätigt hat** (freigegeben ist nicht eingereicht). Dann Bewerbungsdatum, Follow-up fällig (+7 Tage), Chance, Bewerbungsweg, Start im Formular (nur wenn genannt), Briefvariante (Einstiegstyp, Wortzahl, Sprache, Aufwandsstufe). Bei der ersten Rückmeldung "Antwort nach Tagen" und "Hoechste Stufe".
10. **Neue Belege, Korrekturen oder Regeln sofort nachtragen:** in `profil/lebenslauf-master.md` und `profil/erfolge.md`; mechanisch prüfbare Regeln in `profil/regeln.py`.

## Stimme
Klar, konkret, nüchtern. Keine Gedankenstriche. Keine generischen Floskeln. Belege statt Adjektive. Dialogsprache nach `profil/config.json`, Bewerbungssprache je nach Stelle.

## Verbstufen aus Arbeitszeugnissen
Deutsche Zeugnisse staffeln bewusst: "Eigenständige Konzeption und Umsetzung" > "Erstellung von" > "Durchführung von" > "Mitwirkung bei" > "Unterstützung bei". Ein CV-Verb darf die Stufe des Zeugnisses nicht überschreiten. Wo das Zeugnis "Unterstützung" sagt, steht im CV "unterstützt" bzw. "supported", nicht "verantwortet" oder "led". Solche Fälle als `VERB_REGELN` bzw. `HEDGE_PFLICHT` in `profil/regeln.py` festhalten.
