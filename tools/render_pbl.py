"""Render the PBL presentation (SocketIO.pptx) into web-viewable files for GitHub Pages.

    python tools/render_pbl.py

Browsers cannot display .pptx, so this converts the deck once and commits the result:

    docs/pbl/socketio/SocketIO.pdf          full deck as a PDF (opens in any browser)
    docs/pbl/socketio/slides/slide-NN.jpg   one image per slide, for the viewer page
    docs/pbl/socketio/thumbs/slide-NN.jpg   small versions for the thumbnail strip
    docs/pbl/socketio/manifest.json         slide titles + SHA-256 of the .pptx it was made from

SocketIO.pptx itself is only READ - it is never modified and stays in the repository root.

tools/build_docs.py reads manifest.json to write the viewer page and refuses to build if the
.pptx no longer matches it, so a changed presentation can never publish stale slides.
Run this script again whenever SocketIO.pptx changes, then run tools/build_docs.py.

Requires (only for this step, not for build_docs.py):
  * LibreOffice  - the "soffice" command
  * Poppler      - the "pdftoppm" and "pdfinfo" commands
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "tools" / "coursework.json").read_text(encoding="utf-8"))
PBL = DATA["pbl"]
PPTX = ROOT / PBL["pptx"]
OUT = ROOT / "docs" / PBL["outDir"]

SLIDE_WIDTH = 1600   # px, full-size slide images
THUMB_WIDTH = 360    # px, thumbnail strip
JPEG_QUALITY = 85

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def need(command: str) -> str:
    path = shutil.which(command)
    if not path:
        sys.exit(f"error: '{command}' was not found. Install LibreOffice and Poppler (see the docstring).")
    return path


def run(cmd: list[str]) -> None:
    done = subprocess.run(cmd, capture_output=True, text=True)
    if done.returncode != 0:
        sys.exit(f"error: {' '.join(cmd[:2])} failed\n{done.stdout}\n{done.stderr}")


def slide_titles(pptx: Path) -> list[str]:
    """Titles in slide order, read from the title placeholder of every slide (the file is only read)."""
    with zipfile.ZipFile(pptx) as z:
        pres = ET.fromstring(z.read("ppt/presentation.xml"))
        rels = ET.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
        target = {r.get("Id"): r.get("Target") for r in rels.findall("rel:Relationship", NS)}
        titles = []
        for sld in pres.findall("p:sldIdLst/p:sldId", NS):
            name = target[sld.get(f"{{{NS['r']}}}id")].lstrip("/")
            slide = ET.fromstring(z.read(name if name.startswith("ppt/") else f"ppt/{name}"))
            title = ""
            for sp in slide.iter(f"{{{NS['p']}}}sp"):
                ph = sp.find("p:nvSpPr/p:nvPr/p:ph", NS)
                if ph is not None and ph.get("type") in ("title", "ctrTitle"):
                    # A title can hold several lines (paragraphs or line breaks, e.g. the cover slide's
                    # subtitle); the first non-empty line is the title.
                    lines, line = [], ""
                    for para in sp.iter(f"{{{NS['a']}}}p"):
                        for node in para:
                            if node.tag == f"{{{NS['a']}}}br":
                                lines.append(line)
                                line = ""
                            elif node.tag in (f"{{{NS['a']}}}r", f"{{{NS['a']}}}fld"):
                                line += "".join(t.text or "" for t in node.iter(f"{{{NS['a']}}}t"))
                        lines.append(line)
                        line = ""
                    title = next((x.strip() for x in lines if x.strip()), "")
                    break
            titles.append(re.sub(r"\s+", " ", title).strip())
        return titles


def main() -> int:
    if not PPTX.exists():
        sys.exit(f"error: {PPTX} not found")
    soffice, pdftoppm, pdfinfo = need("soffice"), need("pdftoppm"), need("pdfinfo")

    titles = slide_titles(PPTX)
    digest = hashlib.sha256(PPTX.read_bytes()).hexdigest()

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        # Work on a copy so the original is never touched, and use a private LibreOffice profile.
        copy = tmp_dir / PPTX.name
        shutil.copyfile(PPTX, copy)
        run([soffice, f"-env:UserInstallation=file://{tmp_dir / 'profile'}", "--headless", "--norestore",
             "--convert-to", "pdf", "--outdir", str(tmp_dir), str(copy)])
        pdf = tmp_dir / (PPTX.stem + ".pdf")
        if not pdf.exists():
            sys.exit("error: LibreOffice did not produce a PDF")

        info = subprocess.run([pdfinfo, str(pdf)], capture_output=True, text=True).stdout
        pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
        size = re.search(r"^Page size:\s+([\d.]+) x ([\d.]+)", info, re.M)
        slide_height = round(SLIDE_WIDTH * float(size.group(2)) / float(size.group(1)))
        if pages != len(titles):
            sys.exit(f"error: PDF has {pages} pages but the presentation has {len(titles)} slides")

        # Start clean so renamed or removed slides leave nothing behind.
        for sub in ("slides", "thumbs"):
            shutil.rmtree(OUT / sub, ignore_errors=True)
            (OUT / sub).mkdir(parents=True, exist_ok=True)
        for kind, folder, width in (("slides", "slides", SLIDE_WIDTH), ("thumbs", "thumbs", THUMB_WIDTH)):
            run([pdftoppm, "-jpeg", "-jpegopt", f"quality={JPEG_QUALITY},optimize=y", "-scale-to-x", str(width),
                 "-scale-to-y", "-1", str(pdf), str(tmp_dir / kind)])
            for n in range(1, pages + 1):
                made = next(f for f in tmp_dir.glob(f"{kind}-*.jpg") if int(f.stem.rsplit("-", 1)[1]) == n)
                shutil.move(str(made), OUT / folder / f"slide-{n:02d}.jpg")
        shutil.copyfile(pdf, OUT / (PPTX.stem + ".pdf"))

    manifest = {
        "source": PBL["pptx"],
        "sha256": digest,
        "pdf": PPTX.stem + ".pdf",
        "slideWidth": SLIDE_WIDTH,
        "slideHeight": slide_height,
        "slides": [{"n": n, "title": t or f"Slide {n}", "image": f"slides/slide-{n:02d}.jpg",
                    "thumb": f"thumbs/slide-{n:02d}.jpg"} for n, t in enumerate(titles, 1)],
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                       encoding="utf-8", newline="\n")
    total = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6
    print(f"rendered {pages} slides from {PPTX.name} into {OUT.relative_to(ROOT)} ({total:.1f} MB)")
    print("next: python tools/build_docs.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
