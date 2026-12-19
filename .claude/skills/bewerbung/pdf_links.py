#!/usr/bin/env python3
"""Macht Mail und LinkedIn in der Kontaktzeile eines CV-PDFs klickbar.

Aufruf:  python3 .claude/skills/bewerbung/pdf_links.py <pfad/zum/CV.pdf>

Hintergrund: LibreOffice uebernimmt Hyperlinks aus dem docx, schreibt beim PDF-Export aber
keine Link-Annotationen. Dieses Skript sucht die Textstuecke im PDF und legt URI-Annotationen
darueber. Nach jeder PDF-Konvertierung eines CVs laufen lassen; check.py meldet FAIL, wenn der
LinkedIn-Link fehlt. Die Links kommen aus profil/config.json (email, linkedin_anzeige, linkedin_url).
"""
import json
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link

WURZEL = Path(__file__).resolve().parents[3]


def links_aus_config():
    p = WURZEL / "profil" / "config.json"
    if not p.exists():
        print("profil/config.json fehlt. Erst /setup ausfuehren.")
        sys.exit(2)
    c = json.loads(p.read_text(encoding="utf-8"))
    links = {}
    if c.get("linkedin_anzeige") and c.get("linkedin_url"):
        links[c["linkedin_anzeige"]] = c["linkedin_url"]
    if c.get("email"):
        links[c["email"]] = "mailto:" + c["email"]
    return links


def main(pfad):
    LINKS = links_aus_config()
    reader = PdfReader(pfad)
    seite = reader.pages[0]
    stuecke = []

    def visitor(text, cm, tm, fd, fs):
        if text.strip():
            stuecke.append((text, tm[4], tm[5], fs or 9))

    seite.extract_text(visitor_text=visitor)
    breite = float(seite.mediabox.width)

    vorhanden = {a.get_object().get("/A", {}).get("/URI") for a in (seite.get("/Annots") or [])}
    writer = PdfWriter(clone_from=reader)
    gesetzt = []
    for i, (text, x, y, fs) in enumerate(stuecke):
        for anzeige, url in LINKS.items():
            if text.strip() != anzeige:
                continue
            if url in vorhanden:
                gesetzt.append(anzeige)
                continue
            # Ende = Beginn des naechsten Stuecks in derselben Zeile, sonst Spiegelung des
            # Zeilenanfangs (Kontaktzeile ist zentriert).
            naechste = [s for s in stuecke[i + 1:] if abs(s[2] - y) < 1]
            if naechste:
                x_end = naechste[0][1]
            else:
                zeile = [s for s in stuecke if abs(s[2] - y) < 1]
                x_end = breite - zeile[0][1]
            rect = (x, y - fs * 0.25, x_end, y + fs * 0.95)
            writer.add_annotation(page_number=0, annotation=Link(rect=rect, url=url, border=[0, 0, 0]))
            gesetzt.append(anzeige)

    with open(pfad, "wb") as f:
        writer.write(f)
    fehlend = set(LINKS) - set(gesetzt)
    print(f"Links gesetzt: {gesetzt}" + (f", NICHT gefunden: {sorted(fehlend)}" if fehlend else ""))
    return 1 if fehlend else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
