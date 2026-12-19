"""Persoenliche Pruefregeln fuer check.py (fiktives Beispiel).

check.py laedt diese Datei aus profil/regeln.py. Fehlt sie, laufen nur die allgemeinen Regeln.

Hier landen Lehren, die nur fuer DICH gelten: Zeugnis-Wortlaute, Zahlen, Belege, Formulierungen,
die bei dir schon einmal falsch waren. Allgemeine Regeln (gelten fuer jede Person) gehoeren in
.claude/skills/bewerbung/check.py.

Grundsatz: Neue Regel nur, wenn ein Fehler real aufgetreten ist. Jede Regel nennt Anlass und Datum.
FAIL nur fuer Fakten, Verbstufen und ausdrueckliche Vorgaben; Heuristiken als WARN.
Alle Muster werden gegen den kleingeschriebenen Text geprueft.
"""

# (Regex, Begruendung): Treffer = FAIL.
BLOCKLISTE = [
    (r"lagerverwaltungssystem[^.;]{0,40}\b(eingef(ü|ue)hrt|eingefuehrt|verantwortet)\b|\b(led|owned) the (rollout|implementation)",
     "Zeugnis: 'Mitwirkung bei der Einfuehrung'. Zulaessig: 'mitgewirkt' / 'contributed to' (Beispielregel)."),
    (r"workshops? (geleitet|moderiert)|\b(led|ran|facilitated) (client )?workshops",
     "Belegt ist nur die Erstellung von Praesentationsunterlagen fuer Workshops (Beispielregel)."),
]

# (Regex, Begruendung): Treffer = WARN.
WARNLISTE = [
    (r"\b(drei|3|three) standorte|\b(three|3) sites",
     "'3 Standorte' ist [A]. Im Interview nicht als Zeugnisinhalt darstellen (Beispielregel)."),
]

# (Begriff, verbotene Verben, Begruendung): Verb im selben Satz wie der Begriff = WARN.
VERB_REGELN = [
    (r"wettbewerbsanalys|competitor analys", r"\b(erstellt|durchgef(ü|ue)hrt|led|conducted|owned)\b",
     "Zeugnis: 'Unterstuetzung bei Markt- und Wettbewerbsanalysen'. Zulaessig: 'unterstuetzt' / 'supported'."),
]

# (Regex, Begruendung): Satz mit Treffer braucht ein Abschwaechungswort (siehe HEDGE_WOERTER in check.py) = sonst WARN.
HEDGE_PFLICHT = [
    (r"analyse von lagerprozessen|analysis of warehouse processes", "Zeugnis: 'Unterstuetzung bei der Analyse'."),
]

# (Regex, Beschreibung): fehlt im CV = WARN. Verhindert, dass starke Belege beim Umbau verloren gehen.
PFLICHTBELEGE = [
    (r"power bi", "KPI-Report in Power BI, staerkster Ownership-Beleg"),
    (r"supply chain", "Schwerpunkt Supply Chain"),
]

# Zahlen, die im CV stehen duerfen. Alles andere meldet check.py als WARN.
# Jahreszahlen und Datumsangaben filtert check.py vorher heraus.
ERLAUBTE_ZAHLEN = {"1.7", "1.0", "40", "3"}

# Woerter, die im Anschreiben hoechstens 3x vorkommen sollen (z. B. Arbeitgebernamen),
# sonst liest sich der Brief wie der CV in Prosa.
STATIONEN = ["beispiel logistik", "muster consulting"]

# Wortgrenzen fuer CV (Fliesstext laut docx). Basis-CV zaehlen und rund 10 Prozent aufschlagen.
CV_WORTGRENZE = {"de": 650, "en": 700}


def zusatzpruefung(name, text, ist_cv, melde):
    """Optionale eigene Logik, die sich nicht als einfache Regex ausdruecken laesst.

    name: Dateiname, text: Fliesstext des docx, ist_cv: bool,
    melde(stufe, titel, detail=""): stufe ist "FAIL" oder "WARN".
    """
    low = text.lower()
    # Beispiel: Prozentzahl neben "ersetzt" ist ein Selbstwiderspruch.
    if "ersetzte" in low and "prozent" in low:
        melde("WARN", "'ersetzte' neben einer Prozentzahl", "Ersetzt heisst vollstaendig (Beispielregel).")
