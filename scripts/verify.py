"""Uji pedoman, unduhan, paket, dan hasil kompilasi sebelum rilis."""
import argparse
import hashlib
from pathlib import Path
import posixpath
import re
import zipfile
import xml.etree.ElementTree as ET

import fitz
import yaml
from build import ROOT, TARGETS, TEMPLATES

def check(condition, message):
    if not condition:
        raise ValueError(message)


def guide():
    meta = yaml.safe_load((ROOT / "ai/SOURCE-INDEX.yaml").read_text(encoding="utf-8"))
    spec = next(r for r in meta["sources"] if r["id"] == "PEDOMAN-RESMI")
    pdf = ROOT / spec["path"]
    check(hashlib.sha256(pdf.read_bytes()).hexdigest() == spec["sha256"], "Pedoman berubah. Audit ulang.")
    index = (ROOT / "ai/PEDOMAN.md").read_text(encoding="utf-8")
    pairs = re.findall(r"^\| \[(\d+)\]\(\.\./00-pedoman/pedoman.pdf#page=(\d+)\)", index, re.M)
    rules = yaml.safe_load((ROOT / "ai/rules/formatting.yaml").read_text(encoding="utf-8"))
    with fitz.open(pdf) as d:
        check(len(d) == spec["pages"] == 49, "Jumlah halaman pedoman berubah")
        check(pairs == [(str(i), str(i)) for i in range(1, len(d)+1)], "Indeks halaman tidak lengkap")
        for r in rules["rules"]:
            if r["status"] == "template_implementation":
                check("pdf_page" not in r, r["id"])
                continue
            n = r["pdf_page"]
            check(r["status"] == "verified_against_official_guide" and 10 <= n <= 49 and
                  r["printed_page"] == n - 9 and spec["path"] in r["sources"] and
                  r["anchor"] in " ".join(d[n-1].get_text().split()), r["id"])
    for path in [ROOT/"README.md", ROOT/"AI-INDEX.md", *(ROOT/"ai").rglob("*.md")]:
        for uri in re.findall(r'\]\(([^)]+)\)|src="([^"]+)"', path.read_text(encoding="utf-8")):
            target = (uri[0] or uri[1]).split("#")[0]
            if target and not target.startswith(("http:", "https:", "mailto:")):
                check((path.parent/target).exists(), f"{path.name} → {target}")
    print("Indeks 49 halaman, penanda teks aturan, dan tautan lokal lulus.")


def word(path):
    with zipfile.ZipFile(path) as z:
        check(z.testzip() is None, str(path))
        typ = ET.fromstring(z.read("[Content_Types].xml"))
        exts = {n.get("Extension"):n.get("ContentType") for n in typ}
        parts = {n.get("PartName"):n.get("ContentType") for n in typ}
        for name in z.namelist():
            if name.endswith("/") or name == "[Content_Types].xml":
                continue
            mime = parts.get("/"+name) or exts.get(name.split(".")[-1])
            check(mime and (not name.endswith(".png") or mime == "image/png"), f"{path} jenis {name}")
            if name.endswith((".xml", ".rels")):
                node = ET.fromstring(z.read(name))
                if name.endswith(".rels"):
                    parent = posixpath.dirname(posixpath.dirname(name))
                    for link in node:
                        if link.get("TargetMode") == "External":
                            continue
                        target = posixpath.normpath(posixpath.join(parent, link.get("Target"))).lstrip("/")
                        check(target in z.namelist(), f"{path} relasi {target}")
        doc = ET.fromstring(z.read("word/document.xml"))
        return " ".join("".join(doc.itertext()).split())


def check_pdf(path, appendix=False):
    with fitz.open(path) as d:
        check(len(d) and not d.needs_pass, str(path))
        text = []
        destinations = []
        for p in d:
            page = p.get_text()
            text.append(page)
            check("??" not in page, f"{path} halaman {p.number+1} referensi belum terhubung")
            if appendix and "DAFTAR TABEL" in page[:60] and "L2.1" in page:
                for link in p.get_links():
                    if "page" in link:
                        n = link["page"]
                        destinations.append(int(n)-1 if isinstance(n, str) else n)
        if appendix:
            check(len(destinations) >= 2, f"{path} tautan tabel tidak ditemukan")
            a, b = destinations[-2:]
            check(0 <= a < b < len(d) and "Tabel 5.1" in text[a] and "Tabel L2.1" in text[b],
                  f"{path} tujuan tabel salah {a}, {b}")
        check(any(t.strip() for t in text), f"PDF tanpa teks {path}")
        return " ".join(" ".join(text).split())


def downloads():
    count = 0
    for folder in ("00-panduan", "00-output", "00-contoh/output", "00-pedoman"):
        for path in sorted((ROOT/folder).iterdir()):
            if path.suffix not in (".docx", ".pdf"):
                continue
            appendix = folder == "00-output" and path.stem in ("seminar-hasil", "skripsi")
            text = word(path) if path.suffix == ".docx" else check_pdf(path, appendix)
            if path.stem == "panduan-latex":
                check("menjorok 1 cm" in text and "menjorok 1,27 cm" not in text, str(path))
            count += 1
    for name, source in TARGETS.items():
        directory = "00-output" if name in TEMPLATES else "00-contoh/output"
        stem = name.removeprefix("contoh-")
        for ext in (["pdf", "docx"] if stem != "jurnal" else ["pdf"]):
            check((ROOT / directory / f"{stem}.{ext}").is_file(), name+"."+ext)
    check((ROOT/"00-pedoman/pedoman.pdf").read_bytes() == (ROOT/"00-output/pedoman.pdf").read_bytes(),
          "Salinan pedoman berbeda")
    print(f"{count} dokumen unduhan lulus.")


def builds(folder):
    for name in TARGETS:
        check_pdf(folder / (name+".pdf"), name in ("skripsi", "seminar-hasil"))
        log = (folder/(name+".tex.log")).read_text(errors="replace", encoding="utf-8")
        check(not re.search(r"undefined (references|citations)|(?:Citation|Reference) .* undefined|Missing character:|Please \(re\)run Biber",log), name)
        output = (folder/(name+".log")).read_text(errors="replace", encoding="utf-8")
        check("already defined." not in output and "ERROR -" not in output, name)
    print("Sembilan PDF hasil kompilasi dan log lulus.")


def packages():
    with zipfile.ZipFile(ROOT/"dist/Dokumen-RSK.zip") as z:
        files = {str(p.relative_to(ROOT).as_posix()) for d in ("00-output","00-contoh/output","00-panduan","00-pedoman")
                 for p in (ROOT/d).iterdir() if p.suffix in (".pdf", ".docx")}
        check(files == set(z.namelist()) and all(z.read(p) == (ROOT/p).read_bytes() for p in files), "Dokumen-RSK.zip")
    for name in TEMPLATES:
        with zipfile.ZipFile(ROOT/f"dist/Overleaf-{name}.zip") as z:
            check(z.testzip() is None and "main.tex" in z.namelist(), name)
            check(z.read("identitas.tex").decode().splitlines() ==
                  (ROOT/"00-common/identitas.contoh.tex").read_text(encoding="utf-8").splitlines(), name)
            for path in z.namelist():
                if path.endswith((".tex", ".sty")):
                    check(b"../" not in z.read(path), f"{name} {path} lintasan eksternal")
    print("Arsip dokumen dan lima proyek Overleaf lulus.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--paket", action="store_true")
    options = parser.parse_args()
    guide()
    downloads()
    if options.build:
        builds(ROOT/"build/pdf")
    if options.paket:
        packages()
