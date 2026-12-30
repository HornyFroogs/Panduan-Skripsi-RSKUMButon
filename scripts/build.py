"""Kompilasi lintas platform dalam direktori sementara. Sumber pengguna tetap utuh."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = {n: ROOT / f"{i:02}-{n}" for i, n in enumerate(
    ("formulir", "proposal", "seminar-hasil", "skripsi", "jurnal"), 1)}
EXAMPLES = {"contoh-" + n: ROOT / "00-contoh" / n for n in list(TEMPLATES)[1:]}
TARGETS = {**TEMPLATES, **EXAMPLES}


def project(name, directory, private=False):
    """Siapkan proyek mandiri tanpa ketergantungan pada ../ atau pemisah PATH OS."""
    source = TARGETS[name]
    common = ROOT / "00-common"
    prefix = "../../" if name in EXAMPLES else "../"
    files = [(f, f.relative_to(source)) for f in source.rglob("*.tex")]
    for f in common.iterdir():
        if f.suffix in (".sty", ".lbx") or f.name in ("peran.tex", "dosen.tex", "data-mahasiswa.tex"):
            files.append((f, Path(f.name)))
    if name in TEMPLATES:
        ident = common / "identitas.tex"
        if not private or not ident.is_file():
            ident = common / "identitas.contoh.tex"
        files.append((ident, Path("identitas.tex")))
    if name != "formulir":
        bib = source / "pustaka.bib" if name in ("jurnal", "contoh-jurnal") else common / "pustaka.bib"
        files.append((bib, Path("pustaka.bib")))
    for f, dest in files:
        out = directory / dest
        if f == source / (name.removeprefix("contoh-") + ".tex"):
            out = directory / "main.tex"
        out.parent.mkdir(parents=True, exist_ok=True)
        text = f.read_text(encoding="utf-8").replace(prefix + "00-common/", "")
        text = text.replace("../00-common/identitas.tex", "identitas.tex")
        text = text.replace(prefix + "00-gambar/", "00-gambar/")
        if name in EXAMPLES:
            text = text.replace("../gambar/", "gambar/")
        out.write_text(text, encoding="utf-8")
    for folder in [ROOT / "00-gambar"] + ([source.parent / "gambar"] if name in EXAMPLES else []):
        images = directory / folder.name
        images.mkdir()
        for f in folder.iterdir():
            if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".pdf") and not f.name.startswith("buat-"):
                shutil.copyfile(f, images / f.name)
    (directory / "latexmkrc").write_text("$pdf_mode = 5;\n", encoding="ascii")


def compile_pdf(folder, name, output):
    output.mkdir(parents=True, exist_ok=True)
    log = output / (name + ".log")
    with log.open("wb") as stream:
        code = subprocess.run(["latexmk", "-xelatex", "-interaction=nonstopmode",
                               "-halt-on-error", "-file-line-error", "main.tex"],
                              cwd=folder, stdout=stream, stderr=subprocess.STDOUT).returncode
    pdf = folder / "main.pdf"
    if code or not pdf.is_file() or not pdf.stat().st_size:
        raise RuntimeError(f"Kompilasi gagal. Periksa {log}")
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        staged = Path(tmp) / "temp.pdf"
        shutil.copyfile(pdf, staged)
        os.replace(staged, output / (name + ".pdf"))
    shutil.copyfile(folder / "main.log", output / (name + ".tex.log"))
    print(output / (name + ".pdf"), flush=True)


def package(destination):
    destination.mkdir(exist_ok=True, parents=True)
    if (ROOT / "00-common/identitas.tex").exists():
        raise RuntimeError("Buat paket rilis dari salinan bersih tanpa identitas pribadi.")
    with ZipFile(destination / "Dokumen-RSK.zip", "w", ZIP_DEFLATED) as archive:
        for folder in ("00-output", "00-contoh/output", "00-panduan", "00-pedoman"):
            for f in sorted((ROOT / folder).iterdir()):
                if f.suffix in (".pdf", ".docx"):
                    archive.write(f, f.relative_to(ROOT))
    for name in TEMPLATES:
        with tempfile.TemporaryDirectory() as tmp:
            project(name, Path(tmp))
            with ZipFile(destination / f"Overleaf-{name}.zip", "w", ZIP_DEFLATED) as archive:
                for f in sorted(Path(tmp).rglob("*")):
                    if f.is_file():
                        archive.write(f, f.relative_to(tmp))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=[*TARGETS, "semua", "contoh", "paket"])
    args = parser.parse_args()
    if args.target == "paket":
        package(ROOT / "dist")
        return 0
    names = {"semua": TEMPLATES, "contoh": EXAMPLES}.get(args.target, [args.target])
    failed = False
    for name in names:
        try:
            with tempfile.TemporaryDirectory() as tmp:
                project(name, Path(tmp), private=True)
                compile_pdf(Path(tmp), name, ROOT / "build" / "pdf")
        except (OSError, RuntimeError) as exc:
            print(name, exc, file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
