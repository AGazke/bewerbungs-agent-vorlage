#!/usr/bin/env python3
"""Upload-Ordner fuer genau eine Bewerbung vorbereiten.

Aufruf aus dem Projektroot:  python3 .claude/skills/bewerbung/upload.py bewerbungen/<Firma>

Leert bewerbungen/_upload/, kopiert nur die finalen PDFs dieser Firma hinein und gibt den
Abgleich vor dem Absenden aus (Stellentitel, Dateien, Anrede). Im Portal immer nur aus
bewerbungen/_upload/ hochladen.

Anlass: In einem echten Suchlauf wurden einmal die Unterlagen einer anderen Firma hochgeladen,
obwohl der Firmenname im Dateinamen stand. Dateinamen allein schuetzen nicht; der Ordner darf die
falschen Dateien gar nicht erst enthalten.

Voraussetzung: Die PDF-Namen enthalten _<Ordnername>_ (z. B. Alex_Muster_CV_Beispiel_EN.pdf in
bewerbungen/Beispiel/). Braucht pdftotext (poppler).
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path


def pdf_text(p):
    try:
        return subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True,
                              text=True, check=True).stdout
    except Exception:
        return ""


def norm(s):
    """Fuer den Namensvergleich: 'Muster-Firma' = MusterFirma, 'Müller' = Muller, 'A&B' = AandB."""
    import unicodedata
    s = unicodedata.normalize("NFKD", s.replace("&", "and")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", s.lower())


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    ordner = Path(sys.argv[1]).resolve()
    if not ordner.is_dir():
        print(f"Ordner nicht gefunden: {ordner}")
        return 2
    firma = ordner.name
    ziel = ordner.parent / "_upload"

    pdfs = sorted(p for p in ordner.glob("*.pdf") if f"_{firma}_" in p.name)
    fremd = sorted(p.name for p in ordner.glob("*.pdf") if f"_{firma}_" not in p.name)
    if not pdfs:
        print(f"STOPP: keine PDFs mit '_{firma}_' im Namen in {ordner}")
        return 1

    # Inhaltlicher Gegencheck: Das Anschreiben muss die Firma oder ihre Adresse nennen und darf
    # keine andere Bewerbungsfirma im Kopf tragen.
    probleme = []
    anrede = "-"
    andere = {d.name.lower() for d in ordner.parent.iterdir()
              if d.is_dir() and not d.name.startswith("_") and d.name != firma
              # Zweitbewerbung im selben Konzern (Firma vs. Firma_Bereich): Geschwisterordner mit
              # gleichem Firmenpraefix sind keine fremde Firma, sonst stoppt der Kopf-Check faelschlich.
              and d.name.split("_")[0].lower() != firma.split("_")[0].lower()}
    for p in pdfs:
        t = pdf_text(p)
        kopf = "\n".join(t.splitlines()[:15]).lower()
        if "_Anschreiben_" in p.name or "_CoverLetter_" in p.name:
            m = re.search(r"^\s*(Sehr geehrte[^\n]*|Dear [^\n]*|Hallo [^\n]*|Hi [^\n]*)", t, re.M)
            anrede = m.group(1).strip() if m else "nicht gefunden"
            treffer = [a for a in andere if len(a) > 2 and re.search(rf"\b{re.escape(a)}\b", kopf)]
            if treffer:
                probleme.append(f"{p.name}: Kopf nennt andere Firma(n): {', '.join(sorted(treffer))}")
            if norm(firma.split("_")[0]) not in norm(t):
                probleme.append(f"{p.name}: Firmenname '{firma}' steht nicht im Text")

    if probleme:
        print("STOPP, nichts kopiert:")
        for x in probleme:
            print("  " + x)
        return 1

    if ziel.exists():
        shutil.rmtree(ziel)
    ziel.mkdir()
    for p in pdfs:
        shutil.copy2(p, ziel / p.name)

    titel, sid = "-", "-"
    anzeige = ordner / "anzeige.md"
    if anzeige.exists():
        a = anzeige.read_text(encoding="utf-8")
        titel = a.splitlines()[0].lstrip("# ").strip()
        m = re.search(r"Stellen-ID:?\s*([\w-]+)|Ref\.?\s*([\w-]+)", a)
        if m:
            sid = m.group(1) or m.group(2)

    print(f"Upload-Ordner: {ziel}")
    print("Nur aus diesem Ordner hochladen. Er enthaelt ausschliesslich:")
    for p in pdfs:
        print(f"  {p.name}")
    if fremd:
        print(f"(Nicht kopiert, weil ohne '_{firma}_': {', '.join(fremd)})")
    print()
    print("ABGLEICH VOR DEM ABSENDEN (alle drei muessen dieselbe Firma nennen):")
    print(f"  1. Portal zeigt:   {titel}  (ID {sid})")
    print(f"  2. Dateien:        {', '.join(p.name for p in pdfs)}")
    print(f"  3. Anrede im Brief: {anrede}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
