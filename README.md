<div align="center">

<img src="00-gambar/logo-umbuton.png" alt="Logo Universitas Muhammadiyah Buton" width="120">

# Panduan dan Template Skripsi

**Program Studi Rekayasa Sistem Komputer · Fakultas Teknik**<br>**Universitas Muhammadiyah Buton**

Templat LaTeX dan Word untuk lima tahap penyusunan skripsi. Artikel jurnal tersedia dalam LaTeX dan PDF.

[Mulai cepat](#mulai-cepat) · [Unduh dokumen](#dokumen) · [Cara menulis](#menulis-isi-skripsi) · [Perintah](#perintah-menush) · [Aturan format](#aturan-format) · [Masalah umum](#masalah-umum)

</div>

---

Repositori ini berisi pedoman penulisan, formulir, template tiap tahap skripsi, dan contoh yang sudah terisi. Margin, spasi, nomor halaman, daftar isi, dan daftar pustaka diatur otomatis, jadi mahasiswa cukup mengisi teksnya.

## Mulai dari kebutuhan Anda

| Keperluan | Langkah pertama |
|---|---|
| Mengisi dokumen di Word | Pilih tahap pada [tabel unduhan](#dokumen). Setelah membuka dokumen, perbarui daftar otomatis dengan Ctrl+A lalu F9 di Word Windows. |
| Membaca aturan kampus | Cari topik di [peta 49 halaman](ai/PEDOMAN.md) dan buka halaman pedoman yang ditautkan. |
| Meminta bantuan AI | Ikuti [panduan ChatGPT, Claude, Gemini dan Codex](ai/PANDUAN-AGEN.md) untuk audit, penyusunan bab dan matriks revisi. |
| Menulis di Overleaf | Pilih arsip satu tahap dari [halaman rilis](https://github.com/HornyFroogs/Panduan-Skripsi-RSKUMButon/releases). Unggah ZIP sebagai proyek, pilih XeLaTeX dan `main.tex`. |
| Mengompilasi di laptop | Ikuti [pemasangan](#mulai-cepat) dan [petunjuk lintas platform](#kompilasi-lintas-platform). |

## Panduan untuk agen AI

Mulai dari [indeks AI](AI-INDEX.md) dan [instruksi agen](AGENTS.md). Untuk memeriksa naskah, pilih tahap di [panduan bab](ai/CHAPTER-GUIDE.md), lalu gunakan [acuan format](ai/FORMATTING.md) dan [daftar periksa](ai/CHECKLIST.md). Tersedia juga [contoh prompt](ai/prompts/) dan [aturan YAML](ai/rules/).

Gunakan [indeks sumber](ai/SOURCE-INDEX.yaml) dan [urutan prioritas sumber](ai/SOURCE-OF-TRUTH.md). Periksa setiap ketentuan wajib dan nomor halaman langsung di [pedoman resmi](00-pedoman/pedoman.pdf).

## Pratinjau

| Formulir judul | Proposal | Seminar hasil | Skripsi | Artikel jurnal |
| :---: | :---: | :---: | :---: | :---: |
| [<img src="00-gambar/pratinjau/formulir.png" alt="Halaman pertama formulir pengajuan judul" width="160">](00-output/formulir.pdf) | [<img src="00-gambar/pratinjau/proposal.png" alt="Halaman jadwal penelitian pada contoh proposal" width="160">](00-contoh/output/proposal.pdf) | [<img src="00-gambar/pratinjau/seminar-hasil.png" alt="Halaman hasil dengan tabel dan grafik pada contoh seminar hasil" width="160">](00-contoh/output/seminar-hasil.pdf) | [<img src="00-gambar/pratinjau/skripsi.png" alt="Sampul contoh skripsi" width="160">](00-contoh/output/skripsi.pdf) | [<img src="00-gambar/pratinjau/jurnal.png" alt="Halaman pertama contoh artikel jurnal dua kolom" width="160">](00-contoh/output/jurnal.pdf) |

Klik gambar untuk membuka PDF-nya. Nama, NPM, angka hasil, dan peran dosen pada contoh adalah **data fiktif**.

## Dokumen

Folder `01` sampai `05` mengikuti urutan pengerjaan skripsi.

| Tahap | Dokumen | Template | Contoh terisi | Sumber |
| :---: | --- | --- | --- | --- |
| 1 | Formulir Pengajuan Judul | [PDF](00-output/formulir.pdf) · [Word](00-output/formulir.docx) | – | [`01-formulir/`](01-formulir/) |
| 2 | Proposal Skripsi | [PDF](00-output/proposal.pdf) · [Word](00-output/proposal.docx) | [PDF](00-contoh/output/proposal.pdf) · [Word](00-contoh/output/proposal.docx) | [`02-proposal/`](02-proposal/) |
| 3 | Seminar Hasil | [PDF](00-output/seminar-hasil.pdf) · [Word](00-output/seminar-hasil.docx) | [PDF](00-contoh/output/seminar-hasil.pdf) · [Word](00-contoh/output/seminar-hasil.docx) | [`03-seminar-hasil/`](03-seminar-hasil/) |
| 4 | Skripsi | [PDF](00-output/skripsi.pdf) · [Word](00-output/skripsi.docx) | [PDF](00-contoh/output/skripsi.pdf) · [Word](00-contoh/output/skripsi.docx) | [`04-skripsi/`](04-skripsi/) |
| 5 | Artikel Jurnal (IEEE) | [PDF](00-output/jurnal.pdf) | [PDF](00-contoh/output/jurnal.pdf) | [`05-jurnal/`](05-jurnal/) |

Bacaan pendukung:

- **Pedoman Penulisan Skripsi** ([PDF](00-pedoman/pedoman.pdf)): aturan isi, format, dan tata cara.
- **Panduan LaTeX** ([baca di GitHub](00-panduan/panduan-latex.md) · [PDF](00-panduan/panduan-latex.pdf) · [Word](00-panduan/panduan-latex.docx)): cara mengedit tabel, gambar, persamaan, dan sitasi secara rinci.

<details>
<summary><b>Isi tiap dokumen</b></summary>

| Dokumen | Isi |
| --- | --- |
| Formulir judul | Identitas mahasiswa, tiga usulan judul (masing-masing dua halaman), dan halaman verifikasi |
| Proposal | Sampul, lembar persetujuan, abstrak, daftar isi, Bab I–III (termasuk jadwal), daftar pustaka |
| Seminar hasil | Sampul, lembar persetujuan, abstrak, daftar isi/tabel/gambar/lampiran, Bab I–V, daftar pustaka, lampiran |
| Skripsi | Isi seminar hasil, ditambah halaman pengesahan, pernyataan keaslian, dan kata pengantar |
| Artikel jurnal | Ringkasan skripsi dalam dua kolom: abstrak, Pendahuluan, Metode, Hasil dan Pembahasan, Kesimpulan, daftar pustaka |

</details>

## Mulai cepat

> [!TIP]
> Hanya ingin mengisi lewat Word? Unduh berkas Word dari tabel [Dokumen](#dokumen). Tidak perlu memasang apa pun.

### 1. Pasang alat yang dibutuhkan

| Alat | Kegunaan | Pemasangan di macOS |
| --- | --- | --- |
| `xelatex`, `latexmk`, `biber` | Membuat PDF dan daftar pustaka | `brew install --cask mactex-no-gui` |
| `python3` | Mengatur data dan peran dosen | Periksa dengan `./menu.sh cek` |

Untuk Debian atau Ubuntu, pasang paket berikut dari terminal.

```bash
sudo apt update
sudo apt install latexmk biber texlive-xetex texlive-latex-extra texlive-bibtex-extra \
  texlive-publishers texlive-fonts-recommended tex-gyre fonts-texgyre fonts-texgyre-math python3
```

Jalankan `menu.sh` dengan Bash. Perintah `buka` menggunakan `open` di macOS. Di Linux, buka PDF dari folder hasil.

### 2. Ambil repositori dan periksa alatnya

```bash
git clone https://github.com/HornyFroogs/Panduan-Skripsi-RSKUMButon.git
cd Panduan-Skripsi-RSKUMButon
./menu.sh cek
```

### 3. Buat dokumen pertama

```bash
./menu.sh pdf proposal
```

Hasilnya ada di `00-output/proposal.pdf`. Jalankan `./menu.sh` tanpa tambahan apa pun untuk memakai menu interaktif.

## Kompilasi lintas platform

Gunakan Python 3.10 atau lebih baru dan instalasi TeX Live lengkap dengan XeLaTeX, latexmk, Biber, IEEEtran, biblatex-apa, biblatex-ieee dan TeX Gyre. Pasang Times New Roman dan Arial jika tersedia. Periksa font pada PDF sebelum pengumpulan karena templat memiliki font pengganti.

| Sistem | Contoh perintah dari akar repo |
|---|---|
| Windows, PowerShell dengan TeX Live | `py scripts/build.py skripsi` |
| Linux dengan TeX Live | `python3 scripts/build.py skripsi` |
| macOS dengan MacTeX | `python3 scripts/build.py skripsi` |

Ganti `skripsi` dengan `formulir`, `proposal`, `seminar-hasil`, `jurnal`, `semua` atau `contoh`. Perintah Python bekerja dalam salinan sementara dan menyimpan PDF serta log di `build/pdf/`. Gunakan cara ini untuk menulis dokumen pribadi. Jalur Python menyertakan berkas bab, pustaka serta gambar PNG, JPEG dan PDF di `00-gambar/`. Untuk struktur kustom, sesuaikan fungsi `project` atau kompilasi langsung dari folder tahap.

### Identitas mahasiswa

Salin [identitas.contoh.tex](00-common/identitas.contoh.tex) menjadi `00-common/identitas.tex`. Di paket Overleaf, edit `identitas.tex` di akar proyek. Isi pasangan kurung terakhir pada setiap baris yang diperlukan.

```latex
\\newcommand*{\\DataNama}{Nama lengkap Anda}
\\newcommand*{\\DataNPM}{Nomor mahasiswa Anda}
\\newcommand*{\\DataJudul}{Judul penelitian Anda}
\\newcommand*{\\DataTahun}{2026}
```

Nilai kosong mempertahankan isian templat. Formulir menggunakan identitas dan kontak mahasiswa. Tiga usulan judul tetap diisi masing-masing. Tahun pada jadwal penelitian proposal diisi terpisah karena dapat berbeda dari tahun sampul. Artikel memakai `DataArtikel`, nama dan surel. Peran dosen dikelola terpisah. Contoh terisi serta dokumen Word tidak berubah otomatis. Jika menambah berkas identitas setelah kompilasi pertama, lakukan kompilasi penuh.

Berkas identitas pribadi dan folder `build/` diabaikan Git. Perintah `./menu.sh pdf` juga memperbarui PDF yang dilacak Git. Jangan unggah PDF, log atau naskah berisi data pribadi ke repositori publik.

### Pemeriksaan dan penerbitan

Jalankan perintah berikut dalam salinan bersih tanpa berkas identitas pribadi. Ganti `python3` dengan `py` di Windows.

```bash
python3 -m pip install -r requirements.txt
python3 scripts/validate_ai_docs.py
python3 scripts/test_agen.py
python3 scripts/build.py paket
python3 scripts/build.py semua
python3 scripts/build.py contoh
python3 scripts/verify.py --build --paket
```

`dist/Dokumen-RSK.zip` mengemas unduhan yang tersimpan di repo. Lima arsip `Overleaf-*.zip` berisi sumber yang bisa dikompilasi terpisah. Rilis memakai dokumen yang telah ditinjau agar perubahan font di mesin kompilasi tidak diam-diam menggantikan berkas unduhan. Jika ada perubahan visual, periksa dan perbarui unduhan sebelum menaikkan versi.

GitHub Actions menguji dokumen, agen, menu, semua kompilasi dan paket pada Ubuntu sebelum menerbitkan versi. Pemeriksaan kompatibilitas Python di Windows dan macOS berjalan terpisah. Di cabang utama, perubahan pada `VERSION` atau alur penerbitan memicu rilis bila nomor versi belum ada. Rilis yang sudah ada tidak ditimpa.

## Menulis isi skripsi

Contoh di bawah memakai skripsi. Proposal dan seminar hasil bekerja dengan cara yang sama.

### 1. Isi data diri dan judul

Gunakan berkas identitas bersama di atas. Jika memilih pengisian manual, biarkan konfigurasi kosong dan sunting isian di berkas berikut.

| Berkas di `04-skripsi/bab/` | Yang diisi |
| --- | --- |
| `00-sampul.tex` | Sampul dan lembar persetujuan |
| `00c-pengesahan.tex` | Halaman pengesahan |
| `00d-keaslian.tex` | Pernyataan keaslian |
| `00a-abstrak.tex`, `00e-kata-pengantar.tex` | Abstrak dan kata pengantar |

### 2. Atur dosen dan perannya

```bash
./menu.sh peran
```

Pilih nomor dosen untuk Pembimbing I–II, Penguji I–III, Ketua Program Studi, dan Dekan. Tekan Enter untuk mempertahankan pilihan, atau ketik `0` untuk mengosongkan. Pilihan disimpan di `00-common/peran.tex` dan dipakai oleh semua template.

Dosen belum ada di daftar, atau nomornya perlu diubah? Jalankan `./menu.sh dosen`. Di menu itu, ketik `nuptk` atau `nidn` untuk mengganti nomor yang dicetak bagi semua dosen; yang tidak punya nomor tersebut tetap memakai nomor satunya.

Dosen juga dapat ditambahkan manual di [`00-common/dosen.tex`](00-common/dosen.tex), dengan label NIDN atau NUPTK ikut ditulis:

```latex
\newcommand{\dsnBudi}{Budi Santoso, S.T., M.T.}
\newcommand{\nidnBudi}{NIDN. 0912345678}
```

### 3. Tulis isi tiap bab

Satu bab adalah satu berkas di folder `bab/`, misalnya `01-pendahuluan.tex`. Nomor bab, subbab, tabel, dan gambar dibuat otomatis.

```latex
\chapter{PENDAHULUAN}
\section{Latar Belakang}
Paragraf pertama.

Paragraf kedua dipisahkan oleh satu baris kosong.
```

Untuk menambah bab, buat `bab/NN-nama.tex`, lalu tambahkan `\input{bab/NN-nama}` di berkas utama, yaitu `skripsi.tex`.

> [!WARNING]
> Tulis tanda persen sebagai `\%`. Tanda `%` biasa membuat sisa baris dianggap komentar dan hilang dari hasil.

### 4. Tambahkan sumber dan sitasi

Catat setiap sumber satu kali di [`00-common/pustaka.bib`](00-common/pustaka.bib):

```bibtex
@book{ghosh2010,
  author    = {Ghosh, Arunabha and Zhang, Jun and Andrews, Jeffrey G. and Muhamed, Rias},
  title     = {Fundamentals of {LTE}},
  date      = {2010},
  publisher = {Prentice Hall},
}
```

Lalu panggil dengan kuncinya:

| Perintah | Hasil |
| --- | --- |
| `\parencite{ghosh2010}` | (Ghosh et al., 2010) |
| `\textcite{andrews2007}` | Andrews (2007) |
| `\parencite[15]{ghosh2010}` | (Ghosh et al., 2010, hlm. 15) |
| `\cite{capozzi2013}` (khusus jurnal) | [1] |

- Daftar pustaka tersusun otomatis dari sumber yang dikutip.
- Hapus baris `\nocite{...}` di berkas daftar pustaka template. Baris itu hanya menampilkan contoh.
- Artikel jurnal memakai daftar sumber sendiri di [`05-jurnal/pustaka.bib`](05-jurnal/pustaka.bib).

### 5. Buat PDF

```bash
./menu.sh pdf skripsi
```

Berkas Word di `00-output/` adalah template siap pakai. `menu.sh` tidak membuatnya ulang, jadi isi yang Anda tulis di `.tex` hanya muncul di PDF.

Saat membuka berkas Word, pilih **Yes/Ya** ketika diminta memperbarui *field* agar daftar isi, tabel, gambar, dan lampiran terisi. Jika terlewat, tekan Ctrl+A lalu F9.

> [!IMPORTANT]
> Pilih satu cara menulis sejak awal, yaitu LaTeX atau Word. Perubahan di berkas Word tidak kembali ke `.tex`, dan sebaliknya.

## Perintah `menu.sh`

```text
./menu.sh <aksi> <dokumen>
```

| Aksi | Fungsi |
| --- | --- |
| `pdf` | Membuat PDF (artikel jurnal hanya tersedia sebagai PDF) |
| `buka` | Membuka hasil yang sudah dibuat |
| `peran` | Mengatur peran dosen (pembimbing, penguji, dan lainnya) |
| `dosen` | Mengubah NIDN/NUPTK atau menambah dosen |
| `cek` | Memeriksa alat yang terpasang |
| `bersih` | Menghapus berkas sementara |

| Pilihan dokumen | Cakupan | Folder hasil |
| --- | --- | --- |
| `formulir`, `proposal`, `seminar-hasil`, `skripsi`, `jurnal` | Satu dokumen | `00-output/` |
| `semua` (bawaan) | Kelima dokumen di atas | `00-output/` |
| `contoh-proposal`, `contoh-hasil`, `contoh-skripsi`, `contoh-jurnal` | Satu contoh | `00-contoh/output/` |
| `contoh` | Keempat contoh | `00-contoh/output/` |

```bash
./menu.sh pdf skripsi       # satu dokumen
./menu.sh pdf semua         # semua template
./menu.sh pdf contoh        # semua contoh
./menu.sh buka proposal     # buka hasilnya
```

Perintah `pdf semua` dan `pdf contoh` tetap memproses dokumen berikutnya jika ada kegagalan. Kode keluar bernilai 1 bila ada dokumen yang gagal. PDF lama untuk dokumen tersebut tetap tersedia. Periksa log di `build/` sebelum memakai hasilnya.

> [!NOTE]
> `./menu.sh bersih` juga menghapus PDF di folder sumber, misalnya `04-skripsi/skripsi.pdf`. Salinan di `00-output/` dan `00-contoh/output/` tetap ada.

<details>
<summary><b>Memakai VS Code atau TeXstudio</b></summary>

Setiap folder dokumen memiliki `latexmkrc`, sehingga editor dapat langsung memakai XeLaTeX.

- **VS Code:** pasang ekstensi *LaTeX Workshop*, buka berkas utama seperti `04-skripsi/skripsi.tex`, lalu tekan Ctrl+Alt+B (Cmd+Option+B di macOS).
- **TeXstudio:** ubah perintah kompilasi menjadi `latexmk`, bukan `pdflatex`.

Selalu kompilasi berkas utama, bukan berkas di dalam `bab/`. PDF dari editor tersimpan di folder dokumennya, bukan di `00-output/`.

</details>

## Aturan format

Semua aturan ini sudah tertanam di template. Penjelasan lengkapnya ada di [Pedoman](00-pedoman/pedoman.pdf), Bab III.

| Hal | Proposal, seminar hasil, dan skripsi |
| --- | --- |
| Kertas dan margin | A4; kiri 4 cm, atas 4 cm, kanan 3 cm, bawah 3 cm |
| Huruf | Times New Roman 12 pt; judul bab 14 pt tebal |
| Spasi isi | 1,5 spasi, rata kanan-kiri, alinea menjorok 1 cm |
| Satu spasi | Abstrak, daftar, judul dan isi tabel, judul gambar, daftar pustaka, lampiran |
| Judul bab | Di tengah, dimulai pada halaman baru; subbab paling banyak tiga tingkat |
| Tabel | Kotak penuh, judul di **atas**, nomor per bab (Tabel 2.1) |
| Gambar | Judul di **bawah**, nomor per bab (Gambar 3.2) |
| Sitasi | APA edisi ke-7 |

| Bagian | Nomor halaman |
| --- | --- |
| Sampul, persetujuan, pengesahan, keaslian | Tidak ditampilkan |
| Abstrak sampai daftar lampiran | Romawi kecil, tengah bawah |
| Bab I sampai lampiran | Arab; tengah bawah di awal bab, kanan atas di halaman berikutnya |

**Pengecualian:** formulir memakai Arial 12 dengan margin sendiri. Artikel jurnal memakai format IEEE: A4, dua kolom, 10 pt, dengan sitasi bernomor.

## Struktur folder

```text
Panduan-Skripsi-RSKUMButon/
├── menu.sh               pembuat PDF
├── 00-panduan/           panduan penggunaan LaTeX
├── 00-pedoman/           pedoman penulisan skripsi (PDF)
├── 00-contoh/            contoh terisi, dengan hasil di output/
├── 00-output/            hasil PDF dan Word dari template
├── 00-common/            gaya dan data bersama
│   ├── dosen.tex         daftar dosen
│   ├── peran.tex         pembimbing, penguji, ketua prodi, dekan
│   ├── pustaka.bib       daftar sumber proposal, seminar hasil, skripsi
│   └── *.sty, *.lbx      aturan tata letak dan sitasi
├── 00-gambar/            logo dan gambar
├── 01-formulir/          tahap 1
├── 02-proposal/          tahap 2
├── 03-seminar-hasil/     tahap 3
├── 04-skripsi/           tahap 4
│   ├── skripsi.tex       berkas utama
│   └── bab/              isi, satu berkas per bagian
└── 05-jurnal/            tahap 5, satu berkas jurnal.tex
```

Awalan `00` menandai folder pendukung.

## Masalah umum

| Gejala | Solusi |
| --- | --- |
| `File 'skripsi.sty' not found` | Kompilasi berkas utama lewat `./menu.sh` atau `latexmk` |
| `fontspec ... requires XeTeX or LuaTeX` | Ganti pdfLaTeX dengan `latexmk` di editor |
| Kalimat terpotong | Cari tanda `%` tanpa garis miring, lalu ubah menjadi `\%` |
| Sitasi tampil sebagai `?` atau `[kunci]` | Periksa ejaan kunci di `pustaka.bib`, lalu buat ulang dokumen |
| Daftar isi di Word kosong | Tekan Ctrl+A, lalu F9 |
| `xelatex.fmt` tidak ditemukan | Periksa instalasi TeX Live, jalankan `fmtutil-user --byfmt xelatex`, lalu ulangi `./menu.sh cek` |
| `IEEEtran.cls`, `apa.bbx`, atau `ieee.bbx` tidak ditemukan | Pasang paket penerbit dan bibliografi dari bagian Mulai cepat |
| `gagal membuat PDF` | Baca `build/<dokumen>-latex.log` |

Daftar yang lebih lengkap ada di [Panduan LaTeX](00-panduan/panduan-latex.md#12-pemecahan-masalah).

## Catatan penggunaan

Isi `00-contoh/` hanya memperagakan format dan tidak boleh disalin sebagai isi skripsi. Jumlah bimbingan, batas waktu, batas kemiripan, dan syarat administrasi mengikuti ketentuan terbaru Program Studi. Bab IV Pedoman (pengajuan, bimbingan, seminar, dan ujian) juga masih bersifat umum.
