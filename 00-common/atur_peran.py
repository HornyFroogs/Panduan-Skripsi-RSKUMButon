#!/usr/bin/env python3
"""Atur peran dosen (pembimbing, penguji, ketua prodi, dekan) -> menulis ulang 00-common/peran.tex.
Dipanggil dari menu.sh; berjalan interaktif. Data dosen dibaca dari 00-common/dosen.tex.
Dengan argumen "dosen": mengubah nomor identitas (NIDN/NUPTK/tidak ada) atau menambah dosen."""
import re
import sys
from pathlib import Path

COMMON = Path(__file__).resolve().parent
PERAN = [("PembimbingI", "Pembimbing I"), ("PembimbingII", "Pembimbing II"),
         ("PengujiI", "Penguji I"), ("PengujiII", "Penguji II"),
         ("PengujiIII", "Penguji III"),
         ("KetuaProdi", "Ketua Program Studi"), ("Dekan", "Dekan Fakultas Teknik")]
TITIK = "…………………"
TITIK_N = "NIDN/NUPTK. ……………………"   # sama dengan isi "belum diketahui" di dosen.tex


def baca_dosen():
    s = (COMMON / "dosen.tex").read_text(encoding="utf8")
    nama = dict(re.findall(r"\\newcommand\{\\dsn(\w+)\}\{([^}]*)\}", s))
    nidn = dict(re.findall(r"\\newcommand\{\\nidn(\w+)\}\{([^}]*)\}", s))
    return [(k, nama[k], nidn.get(k, "")) for k in nama]


def baca_peran():
    s = (COMMON / "peran.tex").read_text(encoding="utf8")
    cur = {}
    for key, _ in PERAN:
        m = re.search(r"\\newcommand\{\\%s\}\{\\dsn(\w+)\}" % key, s)
        cur[key] = m.group(1) if m else None
    return cur


def tulis(pilih):
    out = [
        "% =====================================================================",
        "%  PERAN DOSEN  --  dipakai otomatis di sampul, lembar persetujuan/pengesahan,",
        "%  kata pengantar, dan abstrak semua dokumen.",
        "%  Diatur lewat  ./menu.sh -> \"Atur dosen / peran\"  atau ubah manual dengan kunci dari dosen.tex",
        "%  (mis. \\dsnAwaluddin dan \\nidnAwaluddin).",
        "% =====================================================================",
    ]
    for key, _ in PERAN:
        k = pilih.get(key)
        if k:
            out.append("\\newcommand{\\%s}{\\dsn%s}\\newcommand{\\%snidn}{\\nidn%s}" % (key, k, key, k))
        else:
            out.append("\\newcommand{\\%s}{%s}\\newcommand{\\%snidn}{%s}" % (key, TITIK, key, TITIK_N))
    (COMMON / "peran.tex").write_text("\n".join(out) + "\n", encoding="utf8")


def baca_nomor(s, kunci):
    """Data nomor seorang dosen: {'NIDN': ..., 'NUPTK': ...} (hanya yang ada)."""
    m = re.search(r"\\newcommand\{\\nidn%s\}\{([^}]*)\}(.*)" % kunci, s)
    if not m:
        return {}
    d = dict(re.findall(r"(NIDN|NUPTK)=(\d+)", m.group(2)))
    d.update(re.findall(r"(NIDN|NUPTK)\. (\d+)", m.group(1)))
    return d


def baris_nomor(kunci, cetak, d):
    return "\\newcommand{\\nidn%s}{%s}   %% NIDN=%s NUPTK=%s" % (kunci, cetak, d.get("NIDN", "-"), d.get("NUPTK", "-"))


def ganti_nomor(s, kunci, cetak, d):
    baru = baris_nomor(kunci, cetak, d)
    s, n = re.subn(r"\\newcommand\{\\nidn%s\}\{[^}]*\}.*" % kunci, lambda _: baru, s)
    return s if n else s.rstrip("\n") + "\n" + baru + "\n"


def pakai_semua(s, utama):
    """Cetak NIDN atau NUPTK untuk semua dosen; yang tidak punya nomor itu memakai nomor satunya."""
    cadangan = "NIDN" if utama == "NUPTK" else "NUPTK"
    for kunci in re.findall(r"\\newcommand\{\\nidn(\w+)\}", s):
        d = baca_nomor(s, kunci)
        label = utama if utama in d else cadangan
        if label in d:
            s = ganti_nomor(s, kunci, "%s. %s" % (label, d[label]), d)
    return s


def pilih_nomor(d):
    """Tanyakan nomor yang dicetak; kembalikan (teks cetak, data nomor), atau None bila batal."""
    print("  1) NIDN (10 digit)   2) NUPTK (16 digit)   3) Tidak punya keduanya   4) Belum diketahui (titik-titik)")
    jenis = input("  Pilihan [batal]: ").strip()
    if jenis == "3":
        return "", {}
    if jenis == "4":
        return TITIK_N, {}
    if jenis not in ("1", "2"):
        return None
    label, panjang = (("NIDN", 10), ("NUPTK", 16))[int(jenis) - 1]
    lama = d.get(label, "")
    nomor = re.sub(r"[\s.-]", "", input("  Nomor %s%s: " % (label, " [%s]" % lama if lama else ""))) or lama
    if not re.fullmatch(r"[0-9]{%d}" % panjang, nomor):
        print("  (%s harus %d digit angka; dibatalkan)" % (label, panjang))
        return None
    return "%s. %s" % (label, nomor), {**d, label: nomor}


def atur_dosen():
    berkas = COMMON / "dosen.tex"
    while True:
        dosen = baca_dosen()
        s = berkas.read_text(encoding="utf8")
        print("\nDaftar dosen (nomor yang dicetak | nomor lain yang tersimpan):")
        for i, (k, n, nd) in enumerate(dosen, 1):
            lain = ["%s %s" % x for x in sorted(baca_nomor(s, k).items()) if x[1] not in nd]
            print("  %d) %s  (%s%s)" % (i, n, nd or "tanpa NIDN/NUPTK", " | " + ", ".join(lain) if lain else ""))
        print("\n  nomor dosen = ubah   t = tambah dosen   nidn / nuptk = cetak nomor itu untuk semua dosen")
        ans = input("Pilihan [selesai]: ").strip().lower()
        if ans == "":
            break
        if ans in ("nidn", "nuptk"):
            s = pakai_semua(s, ans.upper())
            print("  Semua dosen memakai %s; yang tidak punya tetap memakai nomor satunya." % ans.upper())
        elif ans == "t":
            nama = input("  Nama dan gelar: ").strip()
            kunci = input("  Kunci (satu kata, huruf saja, mis. Budi): ").strip()
            if not nama or re.search(r"[{}\\%#&$_^~]", nama) or not re.fullmatch(r"[A-Za-z]+", kunci) \
                    or kunci in [k for k, _, _ in dosen]:
                print("  (nama/kunci tidak valid atau kunci sudah dipakai; dibatalkan)")
                continue
            hasil = pilih_nomor({})
            if hasil is None:
                continue
            s = s.rstrip("\n") + "\n\\newcommand{\\dsn%s}{%s}\n%s\n" % (kunci, nama, baris_nomor(kunci, *hasil))
        elif ans.isdigit() and 1 <= int(ans) <= len(dosen):
            kunci, nama, _ = dosen[int(ans) - 1]
            print("  " + nama)
            hasil = pilih_nomor(baca_nomor(s, kunci))
            if hasil is None:
                continue
            s = ganti_nomor(s, kunci, *hasil)
        else:
            print("  (pilihan tidak valid)")
            continue
        berkas.write_text(s, encoding="utf8")
        print("  00-common/dosen.tex diperbarui.")
    print("Selesai. Buat ulang dokumen dengan menu PDF/Word.")


def main():
    dosen = baca_dosen()
    cur = baca_peran()
    print("\nDaftar dosen:")
    for i, (k, n, nd) in enumerate(dosen, 1):
        print("  %d) %s  (%s)" % (i, n, nd or "tanpa NIDN/NUPTK"))
    print("\nPilih nomor dosen untuk tiap peran. Enter = tetap, 0 = kosongkan.\n")
    pilih = dict(cur)
    for key, label in PERAN:
        sekarang = next((n for k, n, _ in dosen if k == cur[key]), "(kosong)")
        ans = input("%-22s [%s]: " % (label, sekarang)).strip()
        if ans == "":
            continue
        if ans == "0":
            pilih[key] = None
        elif ans.isdigit() and 1 <= int(ans) <= len(dosen):
            pilih[key] = dosen[int(ans) - 1][0]
        else:
            print("  (nomor tidak valid, dilewati)")
    tulis(pilih)
    print("\ncommon/peran.tex diperbarui. Buat ulang dokumen dengan menu PDF/Word.")


if __name__ == "__main__":
    atur_dosen() if sys.argv[1:] == ["dosen"] else main()
