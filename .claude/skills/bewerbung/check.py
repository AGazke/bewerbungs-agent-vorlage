#!/usr/bin/env python3
"""Deterministische Vorabpruefung fuer Bewerbungsunterlagen.

Aufruf (aus dem Projektroot):  python3 .claude/skills/bewerbung/check.py bewerbungen/<Firma>

Faengt mechanische Fehler, bevor der teure Reviewer-Agent laeuft. Urteilsfragen (Narrativ,
"warum diese Firma", Tonalitaet) bleiben beim Reviewer; hier steht nur, was ohne Urteilsvermoegen
entscheidbar ist.

Zwei Regelquellen:
  1. Allgemeine Regeln in dieser Datei (gelten fuer jede Person, stammen aus einem echten Suchlauf).
  2. Persoenliche Regeln in profil/regeln.py (Zeugnis-Wortlaute, erlaubte Zahlen, Pflichtbelege).

Dateinamen-Konvention (wichtig fuer die Erkennung):
  CV:          <Praefix>_CV_<Firma>_<DE|EN>.docx
  Anschreiben: <Praefix>_Anschreiben_<Firma>_DE.docx bzw. <Praefix>_CoverLetter_<Firma>_EN.docx
  PDF jeweils daneben mit gleichem Namen.

Exit-Code 1, wenn mindestens ein FAIL vorliegt. WARN blockiert nicht.
FAIL nur fuer Fakten, Form und ausdrueckliche Vorgaben; Heuristiken sind WARN.

Bewusst akzeptierte WARNs: bewerbungen/<Firma>/check_ok.txt, eine Zeile pro WARN mit einem
Textausschnitt der Meldung und dem Grund, z. B. "Pflichtbeleg fehlt: Power BI | Rolle ohne Datenbezug".

Regressionstest:  python3 .claude/skills/bewerbung/check.py --alle [--snapshot]
Prueft alle Ordner unter bewerbungen/ und vergleicht FAIL/WARN-Zahlen mit
bewerbungen/_check_snapshot.json. Nach jeder neuen oder geaenderten Regel laufen lassen;
--snapshot schreibt den aktuellen Stand als neue Referenz.
"""
import html
import importlib.util
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[3]
PROFIL = WURZEL / "profil"


# ---------------------------------------------------------------------------
# KONFIGURATION AUS profil/
# ---------------------------------------------------------------------------

def lade_config():
    p = PROFIL / "config.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {}


def lade_regeln():
    p = PROFIL / "regeln.py"
    if not p.exists():
        return None
    spec = importlib.util.spec_from_file_location("profil_regeln", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


CONFIG = lade_config()
_R = lade_regeln()


def _r(name, default):
    return getattr(_R, name, default) if _R else default


# ---------------------------------------------------------------------------
# ALLGEMEINE REGELN (fuer jede Person)
# ---------------------------------------------------------------------------

BLOCKLISTE = [
    (r"\bresume\b",
     "EU-Kontext: 'CV', nicht 'resume' (konventionen.md)."),
    (r"\bpassionate\b|\bteam player\b",
     "Generische Floskel ohne Beleg (konventionen.md)."),
    (r"client side of the table",
     "Heisst im Englischen, man war selbst der Kunde. Gemeint: 'worked directly with clients'."),
    (r"whichever team|any team (that )?needs",
     "Untergraebt die bewusste Bewerbung auf ein benanntes Team. Gemeint ist meist: 'open to any of your locations'."),
    (r"described in your (job )?(posting|ad|advert)|as (described|outlined) in the (job )?(posting|ad)",
     "Spiegelsatz ohne Inhalt, spiegelt nur die Anzeige zurueck."),
    (r"declined for\b",
     "Mehrdeutig (klingt, als sei das Folgende abgelehnt worden). Zulaessig: 'declined due to'."),
    (r"for a concrete reason|what i bring is",
     "KI-typische Ankuendigungsfloskel. Direkt mit dem Grund bzw. Beleg beginnen."),
    (r"the kind of work i have done|your posting describes",
     "Anzeigenspiegel plus unbelegte Erfahrungsbehauptung."),
    (r"\b(show|demonstrate|demo)\s+(you|them)\s+(one of |some of )?(my|the|a|an)\b"
     r"|\b(ihnen|euch|dir)\b[^.;]{0,40}\b(zeigen|vorführen|vorfuehren)\b",
     "Nie anbieten, eigene Tools oder Arbeitsergebnisse vorzufuehren. Zulaessig: 'walk you through', 'explain how'."),
    (r"\b2\+?\s*(jahre|jahren)\s+berufserfahrung|\btwo\+?\s*years\s+of\s+(professional|work|full[- ]time)\s+experience",
     "Praktika und Werkstudentenzeit sind keine Vollzeit-Berufserfahrung. Viele Praktikumsanzeigen deckeln\n"
     "Vollzeit-Erfahrung; eine unsaubere Formulierung reisst formal ein Ausschlusskriterium."),
]

WARNLISTE = [
    (r"\baufholen\b|\bcatch up on\b",
     "Lueckenversprechen ('in den ersten Wochen aufholen') wirkt naiv; Luecke benennen und 'moechte ich lernen'."),
    (r"genau solche\w*",
     "Setzt eigene Erfahrung mit dem Produkt der Firma gleich. Pruefen, ob der Beleg das wirklich traegt."),
    (r"take over from (the )?(leadership|founders?|founding team|management)",
     "Klingt aus Praktikantensicht anmassend. Besser: 'where I could be most useful to the leadership team'."),
    (r"\b(most|all) of (that|my) work\b|\bden gro(ss|ß)teil meiner arbeit",
     "Mengenaussage ueber die eigene Arbeit ohne Beleg."),
    (r"\bnow runs\b|\bstill (runs|used)\b|\bcolleagues use\b|\bis used by\b|wird (heute )?genutzt|läuft heute"
     r"|\bnow takes\b|\bis still used\b|läuft bis heute|wird heute noch",
     "Praesens fuer Ergebnisse bei frueheren Arbeitgebern: niemand weiss, ob das heute noch laeuft. Vergangenheit verwenden."),
    (r"in daily use|täglich im einsatz|taeglich im einsatz",
     "Unbelegte Nutzungsbehauptung."),
    (r"\b2\+\s*(jahre|jahren)\s+erfahrung|\b2\+\s*years\s+(of\s+)?experience",
     "Liest ein Screening das als Vollzeit-Erfahrung, reisst es formal ein Ausschlusskriterium."),
    (r"\byour plan to\b|\byou plan to\b",
     "Firmen-Selbstbeschreibung zum 'Plan' umgedeutet? Gegen die Quelle pruefen."),
    (r"(?m)^dear \w+, dear ",
     "Deutsche Kommakonvention im englischen Brief. 'Dear Alex and Sam,'."),
    (r"\b(speed|quickly|fast)\b(?![^.]*\b(days?|weeks?|hours?|tagen?|wochen?|stunden?)\b)",
     "Tempo-Behauptung ohne Zeitangabe im selben Satz. Ohne Beleg streichen."),
    (r"worked on most|am meisten gearbeitet",
     "Selbst-Superlativ ueber die eigene Arbeit ohne Beleg."),
    (r"tools (your|the) team uses|same tools (you|your team) use",
     "Behauptet Insiderwissen ueber die Tools der Zielfirma."),
    (r"\b(claude code|chatgpt|copilot) included\b",
     "Spiegelt die Tool-Nennung der Anzeige. Konkret sagen, wofuer das Tool genutzt wird, oder weglassen."),
    (r"(^|\n)\s*(hinzu|dazu) kam(en)?\b",
     "Absatzbeginn mit 'Hinzu/Dazu kamen' haengt am Vorabsatz und verwischt die Zuordnung."),
    (r"\b(erstellt|schreibt|entwirft|generiert)\w*[^.]{0,40}\banschreiben\b"
     r"|\b(writes?|drafts?|generat\w*|creat\w*)[^.]{0,30}\bcover letters?\b",
     "Ein eigenes Tool, das Anschreiben erstellt, laesst vermuten, auch diese Bewerbung sei generiert."),
    (r"\b[A-Z][a-z]+'s (point|view|idea|remark|insight)",
     "Person per Vorname mit Possessiv suggeriert Naehe. Nur bei echtem Kontakt."),
]

# Allgemeine Abschwaechungswoerter, an denen HEDGE_PFLICHT-Regeln gemessen werden.
HEDGE_WOERTER = (r"unterstützt|unterstützung|unterstuetzt|mitgearbeitet|mitgewirkt|mitgeholfen|mitentwickelt"
                 r"|mitwirkung|mitarbeit|contributed|supported|assisted|wirkte an\b[^.]*\bmit\b")

# Persoenliche Regeln anhaengen.
BLOCKLISTE = BLOCKLISTE + list(_r("BLOCKLISTE", []))
WARNLISTE = WARNLISTE + list(_r("WARNLISTE", []))
VERB_REGELN = list(_r("VERB_REGELN", []))
HEDGE_PFLICHT = list(_r("HEDGE_PFLICHT", []))
PFLICHTBELEGE = list(_r("PFLICHTBELEGE", []))
ERLAUBTE_ZAHLEN = set(_r("ERLAUBTE_ZAHLEN", set()))
STATIONEN = list(_r("STATIONEN", []))
CV_WORTGRENZE = dict(_r("CV_WORTGRENZE", {"de": 680, "en": 750}))
ZUSATZ = _r("zusatzpruefung", None)

BRIEF_MIN, BRIEF_MAX = 420, 545  # Fliesstext-Woerter; Ziel 450 bis 530 (SKILL.md Schritt 4)


class Bericht:
    def __init__(self):
        self.zeilen = []
        self.fails = 0

    def add(self, stufe, datei, text, detail=""):
        self.zeilen.append((stufe, datei, text, detail))
        if stufe == "FAIL":
            self.fails += 1

    def drucken(self):
        farbe = {"FAIL": "\033[91mFAIL\033[0m", "WARN": "\033[93mWARN\033[0m", "OK": "\033[92m OK \033[0m"}
        for stufe, datei, text, detail in self.zeilen:
            print(f"  [{farbe.get(stufe, stufe)}] {datei:<40} {text}")
            if detail:
                for z in detail.split("\n"):
                    print(f"         {z}")


def docx_text(pfad):
    """Fliesstext eines docx, Absatz pro Zeile. Nur echte <w:t>-Runs, Entities aufgeloest."""
    xml = zipfile.ZipFile(pfad).read("word/document.xml").decode("utf-8")
    absaetze = re.findall(r"<w:p[ >].*?</w:p>|<w:p/>", xml, re.S)
    zeilen = [html.unescape("".join(re.findall(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>", a, re.S))) for a in absaetze]
    return "\n".join(zeilen), xml


def ist_cv_datei(p):
    return "_CV_" in p.name


def sprache(p):
    return "en" if p.stem.upper().endswith("_EN") else "de"


# ---------------------------------------------------------------------------
# PRUEFUNGEN PRO DATEI
# ---------------------------------------------------------------------------

def pruefe_docx_mechanik(pfad, xml, b):
    name = pfad.name
    # ATS: Layout-Tabellen, Textboxen und Grafiken brechen Parser.
    for tag, was in [("<w:tbl>", "Tabelle"), ("<w:txbxContent", "Textbox"),
                     ("<w:drawing>", "Grafik"), ("<w:pict>", "Grafik")]:
        if tag in xml:
            b.add("FAIL", name, f"ATS: {was} im Dokument gefunden")
    # Text-Runs ohne Run-Properties erben Word-Standardformatierung statt der Vorlage
    # (fing einen Build-Skript-Bug, bei dem eine Betreffzeile unformatiert rausging).
    ohne_rpr = 0
    for run in re.findall(r"<w:r>(?:(?!</w:r>).)*</w:r>", xml, re.S):
        if re.search(r"<w:t[ >]", run) and "<w:rPr>" not in run:
            ohne_rpr += 1
    if ohne_rpr:
        b.add("FAIL", name, f"{ohne_rpr} Text-Run(s) ohne Run-Properties",
              "Diese Stellen erben Word-Standardformatierung. Meist ein Fehler im Build-Skript.")


def pruefe_text(pfad, text, b, ist_cv):
    name = pfad.name
    low = text.lower()
    melde = lambda stufe, titel, detail="": b.add(stufe, name, titel, detail)

    if "—" in text:
        stellen = [z.strip()[:70] for z in text.split("\n") if "—" in z]
        melde("FAIL", "Gedankenstrich (em-dash) im Text", "\n".join(stellen[:3]))

    if sprache(pfad) == "en":
        m = re.search(r"\b(a\. ?m\.|i\. ?d\. ?r\.|z\. ?b\.|ca\.|bzw\.|usw\.|u\. ?a\.)(?=\s|$|,|\))", low)
        if m:
            melde("FAIL", f"Deutsches Kuerzel in EN-Unterlage: '{m.group(0)}'", "Ausschreiben oder streichen.")

    for muster, grund in BLOCKLISTE:
        m = re.search(muster, low)
        if m:
            melde("FAIL", f"Verbotene Formulierung: '{m.group(0)}'", grund)
    for muster, grund in WARNLISTE:
        m = re.search(muster, low)
        if m:
            melde("WARN", f"Formulierung pruefen: '{m.group(0)}'", grund)

    if not ist_cv:
        # Jede Station mehrfach genannt: liest sich wie der CV in Prosa.
        for st in STATIONEN:
            n = len(re.findall(rf"\b{re.escape(st)}\b", low))
            if n >= 4:
                melde("WARN", f"'{st}' {n}x im Anschreiben",
                      "Je Station moeglichst ein zusammenhaengender Absatz statt Hin- und Herspringen.")
        kontraste = re.findall(r"rather than|instead of|statt nur|nicht nur .{0,40}sondern|, not an? ", low)
        if len(kontraste) >= 3:
            melde("WARN", f"{len(kontraste)} Kontrastfiguren im Anschreiben",
                  "Gehaeufte binaere Zuspitzungen lesen sich maschinell. Hoechstens eine stehen lassen.")
        n = len(re.findall(r"\bi have not\b|\bi have no\b|would be new to me|\bis new to me|wäre neu für mich"
                           r"|\bnoch nicht\b|habe ich nicht|habe keine", low))
        if n > 1:
            melde("WARN", f"{n} Disclaimer-Saetze",
                  "Eine Luecke offen benennen reicht (SKILL.md: Luecke genau einmal).")

    # Datumsformat gemischt (US und UK).
    monate = r"(january|february|march|april|may|june|july|august|september|october|november|december)"
    if re.search(monate + r" \d{1,2}, \d{4}", low) and re.search(r"\b\d{1,2} " + monate + r" \d{4}", low):
        melde("WARN", "Datumsformate gemischt (US und UK)", "Durchgehend eine Schreibweise, z. B. 'March 1, 2027'.")

    # BrE/AmE gemischt.
    bre = re.findall(r"\b(defence|modelling|organisation|optimis\w*|analys(?:e|ed|ing)\b|programme)", low)
    ame = re.findall(r"\b(modeling|organization|optimiz\w*|analyz\w*|program)\b", low)
    if bre and ame:
        melde("WARN", f"BrE/AmE gemischt: {sorted(set(bre))[:3]} neben {sorted(set(ame))[:3]}",
              "In EN-Dokumenten durchgehend eine Schreibweise.")

    n = len(re.findall(r"your role describes|the way your role|the role describes", low))
    if n > 1:
        melde("WARN", f"Anzeige {n}x gespiegelt ('your role describes' o. ae.)", "Hoechstens einmal.")

    # Satzweise Verbstufen (persoenliche VERB_REGELN).
    saetze = [t for zeile in low.split("\n") for t in re.split(r"[;.]", zeile)]
    for begriff, verbote, grund in VERB_REGELN:
        for satz in saetze:
            if not (re.search(begriff, satz) and re.search(verbote, satz)):
                continue
            # Abschwaechung direkt davor oder nachgestellt: das starke Verb gehoert zu etwas anderem.
            if re.search(r"(mitwirkung (an|bei)|mitgewirkt (an|bei)|unterst(ue|ü)tzung bei|contributed to|supported)\s+"
                         r"(der\s+|den\s+|the\s+)?[^,;.]{0,25}?" + begriff, satz):
                continue
            if re.search(r"\b(an|bei)\s+(den\s+|der\s+)?" + begriff + r"[^;.]{0,80}?mitgewirkt", satz):
                continue
            v = re.search(verbote, satz).group(0)
            melde("WARN", f"Verb '{v}' bei '{begriff[:30]}' zu stark", grund)

    for muster, grund in HEDGE_PFLICHT:
        for satz in saetze:
            if re.search(muster, satz) and not re.search(HEDGE_WOERTER, satz):
                melde("WARN", f"Abschwaechung fehlt bei '{muster[:30]}'", grund)

    # "ersetzt" heisst 100 Prozent; mit kleinerer Prozentzahl im selben Satz ein Selbstwiderspruch.
    for satz in saetze:
        if re.search(r"\bersetzt\b|\babgelöst\b|\breplaced\b", satz):
            for z in re.findall(r"(\d{1,3})(?:,\d+)?\s*(?:prozent|%|percent)", satz):
                if int(z) < 100:
                    melde("WARN", f"'ersetzt' zusammen mit {z} Prozent", "Besser absolute Vorher/Nachher-Werte.")

    # Rueckverweis ohne Bezug: klassischer Baustein aus einer anderen Bewerbung.
    for m in re.finditer(r"die (oben )?genannten (\w+)", low):
        wort = m.group(2)
        if low.count(wort) < 2:
            melde("WARN", f"Rueckverweis ohne Bezug: 'die genannten {wort}'",
                  "Der Begriff kommt sonst nicht vor. Nicht angepasster Baustein?")

    # Jahresangabe zur Erfahrung: laedt zur Lesart Vollzeit ein.
    m = re.search(r"\b(two|three|2|3)\+?\s*years\s+of\s+(internship|working[- ]student)|"
                  r"\b(zwei|drei|2|3)\+?\s*jahre\s+(praktikums|werkstudent)", low)
    if m:
        melde("WARN", f"Jahresangabe zur Erfahrung: '{m.group(0)}'",
              "Keine Jahressumme nennen, nur 'internship and working-student experience'.")
    if not ist_cv and re.search(r"\b(knapp|rund|über|fast)?\s*(zwei|drei|\d)\s+jahren?\s+lang\b|\bjahrelang\b"
                                r"|\bfor (almost|nearly|over )?\s*(two|three|\d)\s+years\b", low):
        melde("WARN", "Jahresangabe zur Erfahrung im Anschreiben", "Rolle statt Dauer nennen, die Daten stehen im CV.")

    if ist_cv:
        if len(re.findall(r"\bown\b", low)) > 2:
            melde("WARN", "'own' mehr als zweimal im CV", "Eigenlob-Haeufung, auf eine Nennung kuerzen.")
        for zeile in text.split("\n"):
            if re.search(r"\b(I|my|me|myself)\b|\b(ich|mein\w*|mir|mich)\b", zeile):
                melde("WARN", "Ich-Form im CV", zeile.strip()[:70])
        # Verfuegbarkeit gehoert in die Headline: Die meisten Absagen kommen im Kurzscreening nach 1 bis 3
        # Tagen; ein CV ohne Startdatum oben verliert dort.
        kopf = "\n".join(text.split("\n")[:4])
        if not re.search(r"available|verfügbar|ab (jan|feb|mär|apr|mai|jun|jul|aug|sep|okt|nov|dez)\w* 20\d\d"
                         r"|from (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\w* 20\d\d", kopf, re.I):
            melde("WARN", "Verfuegbarkeit fehlt in der Headline",
                  "Z. B. 'Verfuegbar ab April 2027 fuer sechs Monate in Berlin.'")
        worte = len(text.split())
        grenze = CV_WORTGRENZE.get(sprache(pfad), 750)
        if worte > grenze:
            melde("WARN", f"CV hat {worte} Woerter (Grenze {grenze})", "Mehr Text verliert im Kurzscreening.")
        for muster, was in PFLICHTBELEGE:
            if not re.search(muster, low):
                melde("WARN", f"Pflichtbeleg fehlt: {was}", "Beim Umbau verloren gegangen? Sonst in check_ok.txt begruenden.")
        # Zahlen gegen die Whitelist. Datumsangaben und Jahresbereiche vorher raus.
        if ERLAUBTE_ZAHLEN or _R is not None:
            ohne_datum = re.sub(r"\b\d{1,2}\.\d{1,2}\.(19|20)\d{2}\b|\b\d{1,2}/(19|20)\d{2}\b", " ", text)
            roh = re.findall(r"\d{1,3}(?:[.,]\d{3})+|\d+(?:[.,]\d+)?\s*(?:%|[Pp]rozent)|\d+\+|\d+\s*[-–]\s*\d+|\b\d+[.,]\d+\b",
                             ohne_datum)
            for z in roh:
                norm = re.sub(r"\s*[Pp]rozent", "%", z).replace(" ", "").replace(",", ".")
                if norm in ERLAUBTE_ZAHLEN or re.fullmatch(r"(19|20)\d{2}[-–]((19|20)?\d{2})", norm):
                    continue
                melde("WARN", f"Zahl '{z}' nicht in der Whitelist",
                      "Gegen lebenslauf-master.md pruefen und, wenn korrekt, in profil/regeln.py ERLAUBTE_ZAHLEN eintragen.")

    if ZUSATZ:
        try:
            ZUSATZ(name, text, ist_cv, melde)
        except Exception as e:  # eigene Regeln duerfen die Pruefung nicht abbrechen
            melde("WARN", f"profil/regeln.py zusatzpruefung fehlgeschlagen: {e}")


def pruefe_pdf(docx_pfad, b, soll_seiten=1):
    pdf = docx_pfad.with_suffix(".pdf")
    name = pdf.name
    if not pdf.exists():
        b.add("FAIL", name, "PDF fehlt, nur docx vorhanden")
        return
    if pdf.stat().st_mtime < docx_pfad.stat().st_mtime:
        b.add("FAIL", name, "PDF ist aelter als das docx", "Veraltete Fassung. Neu konvertieren.")
    try:
        from pypdf import PdfReader
    except ImportError:
        b.add("WARN", name, "pypdf nicht installiert, PDF-Pruefung uebersprungen")
        return
    r = PdfReader(str(pdf))
    if len(r.pages) != soll_seiten:
        b.add("FAIL", name, f"{len(r.pages)} Seiten statt {soll_seiten}")
    text = "\n".join(p.extract_text() or "" for p in r.pages)
    person = CONFIG.get("name", "")
    if len(text.strip()) < 400:
        b.add("FAIL", name, "Text-Layer leer oder zu duenn", "Ein ATS kann das Dokument nicht lesen.")
    elif person and person not in text:
        b.add("FAIL", name, "Name im Text-Layer nicht lesbar")
    else:
        b.add("OK", name, f"Text-Layer lesbar, {len(r.pages)} Seite(n)")

    # Inhaltsabgleich docx gegen PDF: Konvertierung kann still scheitern und eine alte PDF stehen lassen.
    norm = lambda t: re.sub(r"[^0-9a-zäöüß]", "", t.lower())
    pdf_n = norm(text)
    absaetze = [a for a in docx_text(docx_pfad)[0].split("\n") if len(a) > 80]
    if absaetze:
        fehlend = [a for a in absaetze if norm(a)[:60] not in pdf_n]
        if len(fehlend) > len(absaetze) // 5:
            b.add("FAIL", name, f"PDF-Inhalt weicht vom docx ab ({len(fehlend)} von {len(absaetze)} Absaetzen fehlen)",
                  f"Veraltete oder fremde PDF. Erster fehlender Absatz: {fehlend[0][:70]}")

    if not ist_cv_datei(docx_pfad):
        # Gestreckte Blocksatzzeile: ein langes Wort am Anfang der Folgezeile zieht die Zeile davor auseinander.
        for zeile in text.splitlines():
            if "|" not in zeile and zeile.count("  ") >= 3:
                b.add("WARN", name, f"Gestreckte Blocksatzzeile: '{zeile.strip()[:70]}'",
                      "Satz umstellen, damit das lange Wort der Folgezeile frueher steht.")
    else:
        # Datum in eigener Zeile heisst: Text davor zu lang, Datum unter die Zeile gerutscht.
        mon = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|Mär|Mai|Okt|Dez)[a-z]*\.?"
        datum = (rf"((\d{{2}}/)?\d{{4}}|{mon} ?\d{{4}})(\s*[–-]\s*((\d{{2}}/)?\d{{4}}|{mon} ?\d{{4}}|today|heute))?")
        for zeile in text.splitlines():
            if re.fullmatch(r"\s*" + datum + r"\s*", zeile):
                b.add("FAIL", name, f"Datum in eigener Zeile umgebrochen: '{zeile.strip()}'",
                      "Text der Zeile kuerzen, bis das Datum im Tabstopp rechts steht.")
        # LinkedIn klickbar (LibreOffice verliert Links beim Export; pdf_links.py setzt sie neu).
        anzeige = CONFIG.get("linkedin_anzeige", "")
        if anzeige:
            uris = [str(a.get_object().get("/A", {}).get("/URI", "")) for a in (r.pages[0].get("/Annots") or [])]
            if not any(anzeige in u for u in uris):
                b.add("FAIL", name, "LinkedIn-Link im PDF nicht klickbar",
                      "python3 .claude/skills/bewerbung/pdf_links.py <CV.pdf> ausfuehren.")


# ---------------------------------------------------------------------------
# PRUEFUNGEN UEBER DEN ORDNER (CV gegen Brief, Brief gegen Anzeige)
# ---------------------------------------------------------------------------

def rumpf(d):
    """Text ohne Kopfzeilen mit Name und Kontakt (in CV und Brief identisch)."""
    person = CONFIG.get("name", "\0")
    mail = CONFIG.get("email", "\0")
    zeilen = docx_text(d)[0].split("\n")
    return "\n".join(z for z in zeilen if mail not in z and z.strip() != person)


def woerter(t):
    return re.findall(r"\w[\w-]*", t.lower())


def fliesstext_w(d):
    """Nur Absaetze ab 25 Woertern: Anschrift, Betreff und Gruss fallen raus."""
    return [w for z in rumpf(d).split("\n") if len(woerter(z)) >= 25 for w in woerter(z)]


def passagen(ws, treffer, n):
    starts = [t for k, t in enumerate(treffer) if k == 0 or t > treffer[k - 1] + n - 1]
    return " | ".join(" ".join(ws[t:t + n]) for t in starts)


def pruefe_ordner(ordner, dateien, b):
    anzeige = ordner / "anzeige.md"
    a_txt = anzeige.read_text(encoding="utf-8").lower() if anzeige.exists() else ""
    cvs = [d for d in dateien if ist_cv_datei(d)]
    briefe = [d for d in dateien if not ist_cv_datei(d)]

    for br in briefe:
        zeilen = docx_text(br)[0].split("\n")
        anrede = next((i for i, z in enumerate(zeilen)
                       if re.match(r"(dear|hello|hallo|liebe|sehr geehrte|hi)\b", z.strip(), re.I)), None)
        erster = next((z for z in zeilen[anrede + 1:] if z.strip()), "") if anrede is not None else ""
        # Austauschbarer Einstieg: Briefe, die so begannen, wurden im Suchlauf durchweg abgelehnt;
        # Briefe mit Gespraechseinladung begannen mit einem Firmen- oder Personenbezug.
        if re.match(r"\s*(i would like to (join|apply)|i am (writing to apply|applying)|i am excited to apply|"
                    r"hiermit bewerbe ich|ich möchte mich|ich bewerbe mich|mit großem interesse)", erster, re.I):
            b.add("FAIL", br.name, "Austauschbarer Briefeinstieg",
                  erster[:70] + "\nErster Satz braucht einen Bezug, der nur fuer diese Firma oder Person stimmt.")
        brieftext = "\n".join(zeilen[anrede + 1:] if anrede is not None else zeilen).lower()
        n_habe = len(re.findall(r"\bhabe ich\b", brieftext))
        if n_habe > 7:
            b.add("WARN", br.name, f"{n_habe}x 'habe ich' im Brief", "Hoechstens 7; Saetze mit anderem Subjekt bauen.")

        absaetze = [z for z in zeilen if len(z.split()) > 40]
        worte = sum(len(z.split()) for z in absaetze)
        if worte < BRIEF_MIN:
            b.add("WARN", br.name, f"Brief zu kurz: {worte} Woerter Fliesstext",
                  "Ziel 450 bis 530 Woerter; offene Anforderungen der Anzeige mit [Z]-Belegen fuellen.")
        if worte > BRIEF_MAX:
            b.add("WARN", br.name, f"Brief zu lang: {worte} Woerter Fliesstext",
                  "Ziel 450 bis 530 Woerter; CV-Wiederholungen streichen.")
        if absaetze:
            satz1 = re.split(r"(?<=[.!?])\s", absaetze[0])[0].lower()
            if re.search(r"your posting|your job ad|the posting|ihre anzeige|ihre stellenanzeige|eure anzeige", satz1):
                b.add("WARN", br.name, "Erster Satz bezieht sich nur auf die Anzeige",
                      "Der Firmenbezug muss aus der Firma kommen, nicht aus 'your posting'.")
        for z in absaetze:
            if z.count(":") >= 3:
                b.add("WARN", br.name, f"{z.count(':')} Doppelpunkte in einem Absatz: Liste in Prosa?", z[:70])
        m = re.search(r"\(1[.,]\d\)", " ".join(absaetze))
        if m:
            b.add("WARN", br.name, f"Kursnote im Anschreiben: '{m.group(0)}'",
                  "Noten gehoeren in den CV; im Brief nur, wenn die Note selbst das Argument ist.")
        m = re.search(r"(daher|deshalb|dadurch|so) weiß ich, dass|(hence|so) i know that", brieftext)
        if m:
            b.add("WARN", br.name, f"Maximen-Satz: '{m.group(0)}'",
                  "Behauptet eine Erkenntnis statt einer Taetigkeit. Durch einen Beleg ersetzen.")
        t = rumpf(br)
        if len(re.findall(r"\bkenne ich\b|\bI know (it |this side )?from\b", t, re.I)) >= 2:
            b.add("WARN", br.name, "Satzform 'kenne ich ...' / 'I know from' mehrfach",
                  "Hoechstens einmal pro Brief, Absatzanfaenge variieren.")
        # Baukasten-Eindruck: gleiche 4-Wort-Folgen in mehreren Absaetzen, gleiches Wort 3x in einem Absatz.
        abs_w = [w for w in (woerter(z) for z in t.split("\n")) if len(w) >= 25]
        stopp = {"und", "die", "der", "das", "ich", "in", "mit", "zu", "den", "ein", "eine", "von", "für", "auf",
                 "the", "and", "to", "of", "a", "for", "with", "i"}
        gesehen = {}
        for n, w in enumerate(abs_w):
            for i in range(len(w) - 3):
                f = w[i:i + 4]
                if f[0] in stopp or f[-1] in stopp:
                    continue
                gesehen.setdefault(" ".join(f), set()).add(n)
        doppelt = [k for k, v in gesehen.items() if len(v) >= 2]
        if doppelt:
            b.add("WARN", br.name, f"{len(doppelt)} 4-Wort-Folge(n) in mehreren Absaetzen", "Erste: " + doppelt[0])
        for w in abs_w:
            zaehl = {}
            for x in w:
                if len(x) >= 6 and x not in {"werden", "worden"}:
                    zaehl[x] = zaehl.get(x, 0) + 1
            haeufig = [x for x, c in zaehl.items() if c >= 3]
            if haeufig:
                b.add("WARN", br.name, f"Wort 3x in einem Absatz: {', '.join(haeufig)}", "Wiederholung aufloesen.")

    # Anzeige deckelt Erfahrung, CV-Ueberschrift sagt "Berufserfahrung": Screener liest das als Vollzeit.
    if re.search(r"\b[0-2]\s*[–-]\s*2 jahre|\bbis zu (2|zwei) jahre|\bmax(imal|\.)? (2|zwei) jahre|"
                 r"\b[0-2]\s*[–-]\s*2 years|up to (2|two) years", a_txt):
        for cv in cvs:
            if re.search(r"^(berufserfahrung|professional experience|work experience)$", docx_text(cv)[0].lower(), re.M):
                b.add("WARN", cv.name, "Anzeige deckelt Erfahrung, CV-Ueberschrift lautet 'Berufserfahrung'",
                      "'Praktika und Werkstudententaetigkeit (neben dem Studium)' bzw. "
                      "'Internships and working-student roles (alongside studies)'.")
    # Pflichtpraktikum verlangt: ausdruecklich pruefen, ob das zutrifft.
    beides_ok = re.search(r"pflichtpraktikum oder freiwillig|freiwilliges praktikum oder pflicht|"
                          r"mandatory or voluntary|voluntary or mandatory", a_txt)
    if re.search(r"pflichtpraktikum|pflicht-praktikum|mandatory internship|curricular internship", a_txt) and not beides_ok:
        for br in briefe:
            b.add("WARN", br.name, "Anzeige verlangt ein Pflichtpraktikum",
                  "Pruefen, ob das zutrifft; wenn nicht, offen sagen und der Pruefung fuer andere Profile zustimmen.")
    # Arbeitsmodus widerspruechlich zwischen CV und Brief.
    modus = {d.name: "hybrid" in docx_text(d)[0].lower() for d in dateien}
    if len(set(modus.values())) > 1:
        for name, hat in modus.items():
            if not hat:
                b.add("WARN", name, "Arbeitsmodus widerspricht dem anderen Dokument (dort 'hybrid')",
                      "CV und Brief gleich formulieren.")

    # Woertliche Doppelungen CV -> Brief: der Brief soll erklaeren, warum ein Beleg zaehlt, nicht den Bullet wiederholen.
    for cv in cvs:
        cv_w = woerter(rumpf(cv))
        cv_ngr = {" ".join(cv_w[i:i + 10]) for i in range(len(cv_w) - 9)}
        for br in briefe:
            br_w = woerter(rumpf(br))
            treffer = [i for i in range(len(br_w) - 9) if " ".join(br_w[i:i + 10]) in cv_ngr]
            if treffer:
                b.add("WARN", br.name, f"{len(treffer)} woertliche 10-Wort-Folge(n) aus dem CV",
                      "Stellen: " + passagen(br_w, treffer, 10))
    # Anzeigen-Echo: 6-Wort-Folgen aus der Anzeige im Brief (Stellentitel in Zeile 1 ausgenommen).
    if anzeige.exists():
        roh = anzeige.read_text(encoding="utf-8")
        an_w = woerter(roh)
        an_ngr = {" ".join(an_w[i:i + 6]) for i in range(len(an_w) - 5)}
        titel_w = woerter(roh.splitlines()[0]) if roh.strip() else []
        an_ngr -= {" ".join(titel_w[i:i + 6]) for i in range(len(titel_w) - 5)}
        for br in briefe:
            br_w = fliesstext_w(br)
            treffer = [i for i in range(len(br_w) - 5) if " ".join(br_w[i:i + 6]) in an_ngr]
            if treffer:
                b.add("WARN", br.name, f"{len(treffer)} woertliche 6-Wort-Folge(n) aus der Anzeige",
                      "Anzeigen-Echo. Stellen: " + passagen(br_w, treffer, 6))


# ---------------------------------------------------------------------------

def alle(snapshot_schreiben=False):
    """Regressionstest ueber alle Bewerbungsordner gegen bewerbungen/_check_snapshot.json."""
    basis = WURZEL / "bewerbungen"
    snap_pfad = basis / "_check_snapshot.json"
    alt = json.loads(snap_pfad.read_text()) if snap_pfad.exists() else {}
    neu = {}
    for d in sorted(p for p in basis.iterdir() if p.is_dir()):
        if d.name.startswith("_") and d.name != "_basis":
            continue
        if not list(d.glob("*.docx")):
            continue
        out = subprocess.run([sys.executable, __file__, str(d)], capture_output=True, text=True).stdout
        out = re.sub(r"\x1b\[[0-9;]*m", "", out)
        neu[d.name] = {"FAIL": len(re.findall(r"\[FAIL\]", out)), "WARN": len(re.findall(r"\[WARN\]", out))}
    geaendert = 0
    for name, z in neu.items():
        a = alt.get(name)
        if a != z:
            geaendert += 1
            vorher = f"{a['FAIL']} FAIL / {a['WARN']} WARN" if a else "neu"
            print(f"  {name:<22} {vorher:>18}  ->  {z['FAIL']} FAIL / {z['WARN']} WARN")
    print(f"\n{len(neu)} Ordner, {geaendert} mit geaenderten Zahlen gegenueber dem Snapshot.")
    if geaendert:
        print("Jede Aenderung pruefen: echter Fund in einem alten Brief, oder Fehlalarm der neuen Regel?")
    if snapshot_schreiben:
        snap_pfad.write_text(json.dumps(neu, indent=1, ensure_ascii=False))
        print(f"Snapshot geschrieben: {snap_pfad}")
    return 0


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--alle":
        return alle("--snapshot" in sys.argv)
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    ordner = Path(sys.argv[1])
    if not ordner.is_dir():
        print(f"Ordner nicht gefunden: {ordner}")
        return 2
    if not PROFIL.exists():
        print("Hinweis: profil/ fehlt, es laufen nur die allgemeinen Regeln. Erst /setup ausfuehren.")
    elif _R is None:
        print("Hinweis: profil/regeln.py fehlt, es laufen nur die allgemeinen Regeln.")

    dateien = sorted(ordner.glob("*.docx"))
    if not dateien:
        print(f"Keine docx in {ordner}")
        return 2

    b = Bericht()
    print(f"\nPruefung: {ordner}\n")
    for d in dateien:
        text, xml = docx_text(d)
        pruefe_docx_mechanik(d, xml, b)
        pruefe_text(d, text, b, ist_cv_datei(d))
        pruefe_pdf(d, b, soll_seiten=1)
    pruefe_ordner(ordner, dateien, b)

    ok_datei = ordner / "check_ok.txt"
    if ok_datei.exists():
        akzeptiert = [z.split("|") for z in ok_datei.read_text(encoding="utf-8").splitlines()
                      if z.strip() and not z.lstrip().startswith("#")]
        for i, (stufe, datei, text, detail) in enumerate(b.zeilen):
            for eintrag in akzeptiert:
                if stufe == "WARN" and eintrag[0].strip() and eintrag[0].strip().lower() in text.lower():
                    grund = eintrag[1].strip() if len(eintrag) > 1 else "check_ok.txt"
                    b.zeilen[i] = ("OK", datei, f"{text} (akzeptiert: {grund})", "")
                    break

    b.drucken()
    print()
    if b.fails:
        print(f"{b.fails} FAIL. Vor dem Reviewer beheben.\n")
        return 1
    warns = sum(1 for z in b.zeilen if z[0] == "WARN")
    print(f"Keine FAILs{f', {warns} WARN zum Pruefen' if warns else ''}.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
