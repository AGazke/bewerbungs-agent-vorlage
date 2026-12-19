#!/usr/bin/env python3
"""Baut einen einseitigen, ATS-freundlichen CV (docx, optional PDF) aus profil/cv.json.

Aufruf aus dem Projektroot:
  python3 .claude/skills/bewerbung/build_cv.py --sprache de                 # Basis-CV nach bewerbungen/_basis/
  python3 .claude/skills/bewerbung/build_cv.py --sprache en --firma Beispiel --stadt Berlin
  python3 .claude/skills/bewerbung/build_cv.py --sprache en --firma Beispiel --cv bewerbungen/Beispiel/cv.json

Optionen:
  --firma   Zielordner bewerbungen/<Firma>/ und Firmenname im Dateinamen (ohne: _basis / "Basis")
  --stadt   ersetzt {STADT} in der Headline (ohne: Wohnort aus config.json)
  --cv      andere JSON-Datei (z. B. eine firmenspezifische Kopie mit umsortierten Bullets)
  --kein-pdf  nur docx bauen

Ohne --kein-pdf wird mit LibreOffice nach PDF konvertiert und pdf_links.py ausgefuehrt.
Kein Layout-Element, das ATS-Parser bricht: keine Tabellen, Textboxen oder Grafiken; Datum per Tabstopp.
Name und Kontakt kommen aus profil/config.json. In Bullets markiert **so** fett gesetzte Teile.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

WURZEL = Path(__file__).resolve().parents[3]

# Layout hier anpassen.
LAYOUT = {
    "schrift": "Calibri",
    "groesse": 10,          # Fliesstext in pt
    "name_groesse": 18,
    "abschnitt_groesse": 11,
    "rand_cm": 1.7,
    "akzent": RGBColor(0x1F, 0x3A, 0x5F),
    "abstand_nach_pt": 2,
}


def lade(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def soffice_pfad():
    for kandidat in (shutil.which("soffice"), shutil.which("libreoffice"),
                     "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if kandidat and Path(kandidat).exists():
            return kandidat
    return None


class CV:
    def __init__(self):
        self.doc = Document()
        s = self.doc.sections[0]
        s.page_height, s.page_width = Cm(29.7), Cm(21.0)
        for seite in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
            setattr(s, seite, Cm(LAYOUT["rand_cm"]))
        self.textbreite = s.page_width - s.left_margin - s.right_margin
        st = self.doc.styles["Normal"]
        st.font.name = LAYOUT["schrift"]
        st.font.size = Pt(LAYOUT["groesse"])
        st.element.rPr.rFonts.set(qn("w:eastAsia"), LAYOUT["schrift"])
        pf = st.paragraph_format
        pf.space_before, pf.space_after, pf.line_spacing = Pt(0), Pt(LAYOUT["abstand_nach_pt"]), 1.0

    # Jeder Run bekommt explizite Run-Properties (check.py prueft das).
    def run(self, p, text, fett=False, kursiv=False, groesse=None, farbe=None):
        r = p.add_run(text)
        r.font.name = LAYOUT["schrift"]
        r.font.size = Pt(groesse or LAYOUT["groesse"])
        r.bold, r.italic = fett, kursiv
        if farbe is not None:
            r.font.color.rgb = farbe
        return r

    def rich(self, p, text, **kw):
        """Text mit **fett**-Markierung."""
        for i, teil in enumerate(re.split(r"\*\*", text)):
            if teil:
                self.run(p, teil, fett=(i % 2 == 1) or kw.get("fett", False),
                         kursiv=kw.get("kursiv", False), groesse=kw.get("groesse"))

    def link(self, p, text, url, groesse):
        r_id = self.doc.part.relate_to(url, RT.HYPERLINK, is_external=True)
        h = OxmlElement("w:hyperlink")
        h.set(qn("r:id"), r_id)
        r = OxmlElement("w:r")
        rpr = OxmlElement("w:rPr")
        fonts = OxmlElement("w:rFonts")
        for a in ("w:ascii", "w:hAnsi", "w:cs"):
            fonts.set(qn(a), LAYOUT["schrift"])
        rpr.append(fonts)
        for tag in ("w:sz", "w:szCs"):
            sz = OxmlElement(tag)
            sz.set(qn("w:val"), str(int(groesse * 2)))
            rpr.append(sz)
        r.append(rpr)
        t = OxmlElement("w:t")
        t.set(qn("xml:space"), "preserve")
        t.text = text
        r.append(t)
        h.append(r)
        p._p.append(h)

    def absatz(self, ausrichtung=None, vor=0, nach=None, tab_rechts=False):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(vor)
        if nach is not None:
            pf.space_after = Pt(nach)
        if ausrichtung:
            p.alignment = ausrichtung
        if tab_rechts:
            pf.tab_stops.add_tab_stop(self.textbreite, WD_TAB_ALIGNMENT.RIGHT)
        return p

    def kopf(self, cfg, headline):
        p = self.absatz(WD_ALIGN_PARAGRAPH.CENTER, nach=2)
        self.run(p, cfg["name"], fett=True, groesse=LAYOUT["name_groesse"], farbe=LAYOUT["akzent"])
        p = self.absatz(WD_ALIGN_PARAGRAPH.CENTER, nach=6)
        g = LAYOUT["groesse"] - 1
        teile = [("text", cfg.get("wohnort", ""))]
        if cfg.get("telefon"):
            teile.append(("text", cfg["telefon"]))
        if cfg.get("email"):
            teile.append(("link", cfg["email"], "mailto:" + cfg["email"]))
        if cfg.get("linkedin_anzeige"):
            teile.append(("link", cfg["linkedin_anzeige"], cfg.get("linkedin_url", "https://" + cfg["linkedin_anzeige"])))
        teile = [t for t in teile if t[1]]
        for i, t in enumerate(teile):
            if i:
                self.run(p, "  |  ", groesse=g)
            if t[0] == "link":
                self.link(p, t[1], t[2], g)
            else:
                self.run(p, t[1], groesse=g)
        p = self.absatz(WD_ALIGN_PARAGRAPH.CENTER, nach=4)
        self.rich(p, headline, kursiv=True)

    def abschnitt(self, titel):
        p = self.absatz(vor=6, nach=2)
        self.run(p, titel.upper(), fett=True, groesse=LAYOUT["abschnitt_groesse"], farbe=LAYOUT["akzent"])
        # Linie unter der Ueberschrift als Absatzrahmen (kein Grafikobjekt, ATS-neutral).
        pbdr = OxmlElement("w:pBdr")
        unten = OxmlElement("w:bottom")
        for k, v in (("w:val", "single"), ("w:sz", "4"), ("w:space", "1"), ("w:color", "1F3A5F")):
            unten.set(qn(k), v)
        pbdr.append(unten)
        p._p.get_or_add_pPr().append(pbdr)

    def eintrag(self, e):
        p = self.absatz(vor=3, nach=0, tab_rechts=True)
        self.rich(p, e["titel"], fett=True)
        if e.get("datum"):
            p.add_run().add_tab()
            self.run(p, e["datum"])
        if e.get("untertitel"):
            p = self.absatz(nach=1)
            self.run(p, e["untertitel"], kursiv=True)
        for b in e.get("bullets", []):
            p = self.doc.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(1)
            self.rich(p, b)

    def zeilen(self, zs):
        for z in zs:
            p = self.absatz(nach=1)
            self.run(p, z["label"] + ": ", fett=True)
            self.rich(p, z["text"])

    def speichern(self, pfad):
        self.doc.save(pfad)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sprache", choices=["de", "en"], required=True)
    ap.add_argument("--firma")
    ap.add_argument("--stadt")
    ap.add_argument("--cv", default=str(WURZEL / "profil" / "cv.json"))
    ap.add_argument("--kein-pdf", action="store_true")
    a = ap.parse_args()

    cfg_pfad = WURZEL / "profil" / "config.json"
    if not cfg_pfad.exists():
        print("profil/config.json fehlt. Erst /setup ausfuehren (oder profil.beispiel nach profil kopieren).")
        return 2
    cfg = lade(cfg_pfad)
    daten = lade(a.cv).get(a.sprache)
    if not daten:
        print(f"Keine Daten fuer Sprache '{a.sprache}' in {a.cv}")
        return 2

    stadt = a.stadt or cfg.get("wohnort", "")
    cv = CV()
    cv.kopf(cfg, daten["headline"].replace("{STADT}", stadt))
    for ab in daten["abschnitte"]:
        cv.abschnitt(ab["titel"])
        for e in ab.get("eintraege", []):
            cv.eintrag(e)
        if ab.get("zeilen"):
            cv.zeilen(ab["zeilen"])

    ordner = WURZEL / "bewerbungen" / (a.firma or "_basis")
    ordner.mkdir(parents=True, exist_ok=True)
    praefix = cfg.get("dateiname_praefix") or re.sub(r"\W+", "_", cfg["name"]).strip("_")
    docx = ordner / f"{praefix}_CV_{a.firma or 'Basis'}_{a.sprache.upper()}.docx"
    cv.speichern(docx)
    print(f"docx: {docx.relative_to(WURZEL)}")

    if a.kein_pdf:
        return 0
    so = soffice_pfad()
    if not so:
        print("LibreOffice nicht gefunden, PDF uebersprungen (macOS: brew install --cask libreoffice).")
        return 1
    subprocess.run([so, "--headless", "--convert-to", "pdf", "--outdir", str(ordner), str(docx)],
                   check=True, capture_output=True)
    pdf = docx.with_suffix(".pdf")
    if not pdf.exists():
        print("PDF-Konvertierung fehlgeschlagen.")
        return 1
    subprocess.run([sys.executable, str(Path(__file__).with_name("pdf_links.py")), str(pdf)], check=False)
    print(f"pdf:  {pdf.relative_to(WURZEL)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
