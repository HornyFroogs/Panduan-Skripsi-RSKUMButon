"""Asisten lokal RSK. Tidak menjalankan LaTeX atau mengirim naskah ke layanan lain."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

import fitz
import yaml

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "00-pedoman/pedoman.pdf"
RULES = yaml.safe_load((ROOT / "ai/rules/formatting.yaml").read_text(encoding="utf-8"))
LIMITS = {r["topic"]: r["requirement"] for r in RULES["rules"] if "pdf_page" in r}
CITE = re.compile(r"\\((?:no|text|paren|auto|foot|smart)?cite\w*)\*?(?:\s*\[[^\]]*\])*\s*\{([^}]+)\}", re.I)
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
CHAPTERS = {
    1: ("Pendahuluan", "19–20", "Bukti masalah → kesenjangan → pertanyaan → tujuan → manfaat, batasan dan sistematika."),
    2: ("Tinjauan pustaka", "20–21", "Bandingkan studi, sumber teori asli, kerangka pikir dan hipotesis bila diperlukan."),
    3: ("Metode penelitian", "21–24", "Tuliskan lokasi, waktu, alat, bahan, urutan kerja, variabel, satuan dan teknik analisis."),
    4: ("Hasil dan pembahasan", "24–25", "Hubungkan indikator dan data dengan tujuan. Bahas penyebab, studi pembanding dan keterbatasan."),
    5: ("Kesimpulan dan saran", "25", "Jawab setiap masalah secara berurutan tanpa sitasi atau temuan baru. Dasarkan saran pada hasil."),
}


def search(query):
    terms = set(re.findall(r"\w+", query.lower()))
    rows = []
    with fitz.open(GUIDE) as doc:
        for n, page in enumerate(doc, 1):
            text = " ".join(page.get_text().split())
            hits = list(terms & set(re.findall(r"\w+", text.lower())))
            if hits:
                idx = text.lower().find(query.lower())
                score = (idx >= 0, len(hits), 10 <= n <= 40, -n)
                pos = idx if idx >= 0 else min(text.lower().index(h) for h in hits)
                rows.append((score, n, text[max(0, pos-65):pos+155]))
    for _, n, excerpt in sorted(rows, reverse=True)[:5]:
        print(f"00-pedoman/pedoman.pdf#page={n}  …{excerpt}…")
    if not rows:
        print("Tidak ditemukan. Konfirmasikan ke prodi bila menyangkut ketentuan setempat.")


def tex_text(path):
    raw = path.read_text(encoding="utf-8-sig")
    raw = re.sub(r"(?<!\\)%[^\n]*", "", raw)
    raw = re.sub(r"\\verb\*?(.)(.*?)\1", "", raw)
    return re.sub(r"\\begin\{(verbatim|lstlisting)\}.*?\\end\{\1\}", "", raw, flags=re.S)


def citations(paths, bib):
    keys = re.findall(r"^\s*@(?!(?:comment|string|preamble)\b)\w+\s*[{(]\s*([^,\s]+)", bib.read_text(encoding="utf-8"), re.M | re.I)
    for key, count in Counter(keys).items():
        if count > 1:
            yield f"{bib.name} | kunci ganda {key}. Gabungkan atau bedakan entri."
    used = set()
    for f in paths:
        text = tex_text(f)
        for match in CITE.finditer(text):
            where = f"{f.name} baris {text.count(chr(10), 0, match.start())+1}"
            if match[1].lower() == "nocite":
                yield f"{where} | nocite memaksa entri tampil. Hapus contoh sebelum pengumpulan."
                continue
            for key in map(str.strip, match[2].split(",")):
                used.add(key)
                if key not in keys:
                    yield f"{where} | {key} tidak ada di {bib.name}. Periksa kunci dan sumber asli."
    if set(keys) - used:
        yield f"{bib.name} | {len(set(keys)-used)} entri tidak terdeteksi di teks. Boleh tersimpan di basis data bersama."


def consistency(paths):
    items = {}
    for f in paths:
        blocks = re.split(r"\\section\*?\{([^}]+)\}", tex_text(f))
        for section, body in zip(blocks[1::2], blocks[2::2]):
            key = section.strip().lower()
            if key in ("rumusan masalah", "tujuan penelitian", "kesimpulan"):
                group = re.search(r"\\begin\{enumerate\}(.*?)\\end\{enumerate\}", body, re.S)
                if group:
                    items[key] = [" ".join(t.split()) for t in re.split(r"\\item\b", group[1])[1:]]
                elif key == "kesimpulan":
                    rows = re.findall(r"^\s*\d+\s*&[^&\n]+&\s*([^\n]+?)\s*\\\\", body, re.M)
                    if rows:
                        items[key] = rows
    if not items:
        yield "Butir enumerate tidak ditemukan. Petakan hubungan antarbagian secara manual."
        return
    order = ["rumusan masalah", "tujuan penelitian", "kesimpulan"]
    if len(set(map(len, items.values()))) > 1:
        yield "Jumlah butir berbeda. Periksa pasangan yang belum terjawab."
    yield "Pemetaan berdasarkan urutan. Periksa makna dan bukti setiap baris."
    yield "No. | Masalah | Tujuan | Kesimpulan"
    for i in range(max(map(len, items.values()))):
        yield " | ".join([str(i+1)] + [items[k][i] if i < len(items.get(k, [])) else "—" for k in order])


def check_tex(path, bib, stage):
    files = sorted(path.rglob("*.tex")) if path.is_dir() else [path]
    if not files:
        raise ValueError("Tidak ada sumber .tex.")
    if stage != "formulir":
        if bib is None:
            directory = path if path.is_dir() else path.parent
            bib = directory / "pustaka.bib"
            if not bib.exists() and directory.name in ("02-proposal", "03-seminar-hasil", "04-skripsi"):
                bib = directory.parent / "00-common/pustaka.bib"
        if bib.is_file():
            yield from citations(files, bib)
        else:
            yield "Belum memeriksa sitasi. Tentukan --bib berkas.bib."
    for f in files:
        text = tex_text(f)
        if re.search(r"…{2,}|Nama Mahasiswa|202x|\[uraikan|\[nama metode", text, re.I):
            yield f"{f.name} | kemungkinan isian templat. Periksa hasil akhir setelah mengisi identitas."
        if stage in ("jurnal", "formulir"):
            continue
        for i, part in enumerate(re.findall(r"\\begin\{abstrak\}(.*?)\\end\{abstrak\}", text, re.S), 1):
            body, *keys = re.split(r"\\textbf\{(?:Kata kunci|Keywords)\s*:?\}", part, flags=re.I)
            count = len(re.findall(r"\b[\w-]+\b", re.sub(r"\\[A-Za-z]+", "", body)))
            loc = f"{f.name} abstrak {i}"
            limit = LIMITS["abstract"]
            if count > limit["max_words"]:
                yield f"{loc} | sekitar {count} kata. Ringkas hingga {limit['max_words']} kata (PDF 18)."
            if CITE.search(body):
                yield f"{loc} | sitasi dalam abstrak. Pindahkan ke bagian isi (PDF 18)."
            if re.search(r"\n\s*\n", body.strip()):
                yield f"{loc} | periksa pemisahan paragraf (PDF 18)."
            low, high = limit["keywords"]
            if not keys or not low <= len([k for k in re.split("[,;]", keys[0]) if k.strip()]) <= high:
                yield f"{loc} | periksa {low}–{high} kata kunci (PDF 18)."
        for body in re.findall(r"\\section\{Kesimpulan\}(.*?)(?=\\section|\Z)", text, re.S|re.I):
            if CITE.search(body):
                yield f"{f.name} | periksa sitasi pada kesimpulan (PDF 25)."
    if stage not in ("formulir", "jurnal"):
        yield from consistency(files)


def check_pdf(path, stage):
    with fitz.open(path) as doc:
        for i, page in enumerate(doc, 1):
            if abs(page.rect.width-595.28) > 3 or abs(page.rect.height-841.89) > 3:
                yield f"PDF {i} | ukuran berbeda dari A4. Periksa orientasi dan ukuran."
            text = page.get_text()
            if not text.strip():
                yield f"PDF {i} | tanpa teks terbaca. Periksa pemindaian atau halaman kosong."
            if "??" in text:
                yield f"PDF {i} | periksa referensi silang bertanda ??."
            if stage not in ("formulir", "jurnal") and re.search(r"(?m)^BAB [IVX]+\s*$", text):
                spans = [s for b in page.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]
                         for line in b.get("lines", []) for s in line["spans"]
                         if len(s["text"]) > 35 and s["bbox"][1] > 115]
                if spans:
                    common = Counter((s["font"], round(s["size"], 1)) for s in spans).most_common(1)[0][0]
                    if "timesnewroman" not in common[0].lower() or abs(common[1]-12) > .3:
                        yield f"PDF {i} | sampel teks {common[0]} {common[1]} pt. Cek Times New Roman 12 pt (PDF pedoman 27)."
            if stage not in ("formulir", "jurnal") and i > 1:
                for block in page.get_text("blocks"):
                    if block[6] == 0 and 110 < block[1] < 750 and (block[0] < 111 or block[2] > page.rect.width-83):
                        yield f"PDF {i} | teks mungkin melewati margin horizontal. Periksa secara visual (PDF pedoman 27)."
                        break


def check_word(path, stage):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
        for i, section in enumerate(root.iter(W+"sectPr"), 1):
            if stage not in ("formulir", "jurnal"):
                margins = section.find(W+"pgMar")
                for side, cm in LIMITS["margins"].items():
                    key = side.removesuffix("_cm")
                    value = margins.get(W+key) if margins is not None else None
                    if value is None or abs(float(value)*2.54/1440-cm) > .05:
                        yield f"Bagian {i} | periksa margin {key} terhadap {cm} cm (PDF 27)."
        if stage not in ("formulir", "jurnal"):
            for section in root.iter(W+"sectPr"):
                sz = section.find(W+"pgSz")
                if sz is not None and any(abs(int(sz.get(W+k, 0))-v) > 35 for k,v in [("w",11906),("h",16838)]):
                    yield "Periksa ukuran kertas Word terhadap A4 (PDF 27)."
            styles = ET.fromstring(z.read("word/styles.xml"))
            normal = styles.find(f"{W}style[@{W}styleId='Normal']")
            if normal is not None:
                for tag, attr, wanted, desc in [("rFonts","ascii","Times New Roman","jenis huruf"),
                        ("sz","val","24","ukuran 12 pt"),("spacing","line","360","spasi 1,5"),
                        ("ind","firstLine","567","inden 1 cm")]:
                    node = normal.find(".//"+W+tag)
                    value = node.get(W+attr) if node is not None else None
                    if value and value != wanted:
                        yield f"Gaya Normal | periksa {desc} pada teks isi (nilai XML {value}, PDF 27–28)."
        for i, para in enumerate(root.iter(W+"p"), 1):
            t = "".join(n.text or "" for n in para.iter(W+"t"))
            if re.search(r"Nama Mahasiswa|202x|\[uraikan|JUDUL SKRIPSI", t, re.I):
                yield f"Paragraf XML {i} | periksa isian contoh."


def revision(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"penelaah", "masukan"} <= set(reader.fieldnames or []):
            raise ValueError("Kolom CSV wajib penelaah dan masukan.")
        print("| ID | Penelaah | Masukan | Halaman baru | Tindakan | Status |\n|---|---|---|---|---|---|")
        for i, row in enumerate(reader, 1):
            cells = [(row[k] or "").replace("|", r"\|").replace("\n", "<br>") for k in ("penelaah", "masukan")]
            print(f"| R{i:02d} | {cells[0]} | {cells[1]} | — | — | Belum diverifikasi |")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    commands = p.add_subparsers(dest="cmd", required=True)
    commands.add_parser("cari").add_argument("query")
    commands.add_parser("bab").add_argument("number", type=int, choices=CHAPTERS)
    commands.add_parser("revisi").add_argument("path", type=Path)
    a = commands.add_parser("audit")
    a.add_argument("path", type=Path)
    a.add_argument("--bib", type=Path)
    a.add_argument("--tahap", required=True, choices=["formulir", "proposal", "seminar-hasil", "skripsi", "jurnal"])
    args = p.parse_args()
    if args.cmd == "cari":
        search(args.query)
    elif args.cmd == "bab":
        title, pages, instruction = CHAPTERS[args.number]
        print(f"{title} · 00-pedoman/pedoman.pdf halaman {pages}\n{instruction}")
        print((ROOT / "ai/prompts/bab.md").read_text(encoding="utf-8"))
    elif args.cmd == "revisi":
        revision(args.path)
    else:
        f = args.path
        if f.is_dir() or f.suffix.lower() == ".tex":
            result = check_tex(f, args.bib, args.tahap)
        elif f.suffix.lower() == ".pdf":
            result = check_pdf(f, args.tahap)
        elif f.suffix.lower() == ".docx":
            result = check_word(f, args.tahap)
        else:
            p.error("Pilih folder LaTeX, .tex, .pdf, atau .docx.")
        print(f"# Pemeriksaan awal · {args.tahap} · {f.name}")
        for item in result:
            print(item)
        print("Periksa kembali makna, sumber asli, hasil render dan ketentuan prodi. Tidak ada keputusan kelulusan otomatis.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, zipfile.BadZipFile, ET.ParseError) as exc:
        sys.exit(str(exc))
