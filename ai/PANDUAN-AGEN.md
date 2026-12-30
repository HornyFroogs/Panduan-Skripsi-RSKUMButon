# Menggunakan agen untuk memeriksa skripsi

Mulai dengan [peta 49 halaman](PEDOMAN.md). Buka halaman PDF yang dirujuk, lalu tentukan tahap dokumen. Untuk pengajuan judul, ketentuan sepuluh artikel berlaku per usulan (PDF 36–37). Untuk penelitian terdahulu di Bab II, periksa empat penelitian dalam sepuluh tahun terakhir (PDF 21). Jangan memindahkan persyaratan dari satu tahap ke tahap lain.

## Menggunakan ChatGPT, Claude, Gemini atau Codex

1. Di ChatGPT, Claude atau Gemini, lampirkan naskah yang sudah disamarkan, pedoman PDF, [instruksi agen](../AGENTS.md), peta halaman dan prompt yang sesuai. Jika lampiran terbatas, sertakan bagian pedoman yang relevan beserta nomor halaman PDF. Jangan mengandalkan tautan repositori yang belum dibuka.
2. Di Codex, buka repositori, minta agen membaca AGENTS.md, lalu berikan lokasi salinan kerja naskah dan tahap dokumen. Hindari memasukkan data mahasiswa ke repositori publik.
3. Gunakan permintaan berikut dengan mengganti bagian dalam kurung siku.

> Periksa [proposal] saya berdasarkan [versi berkas]. Baca dahulu instruksi agen dan sumber yang tersedia. Tampilkan lokasi, bukti singkat, aturan beserta halaman pedoman, dampak dan usulan perbaikan. Bedakan kewajiban, anjuran, contoh dan hal yang perlu dikonfirmasi. Jangan mengubah berkas asli. Jika bukti kurang, tuliskan data yang diperlukan.

| Kebutuhan | Panduan |
|---|---|
| Audit tahap proposal | [Audit proposal](prompts/audit-proposal.md) |
| Menyusun Bab I–V | [Pendamping bab](prompts/bab.md) |
| Audit seminar hasil atau skripsi | [Pemeriksaan menyeluruh](prompts/audit.md) |
| Sitasi, DOI dan keaslian data | [Penelusuran bukti](prompts/sumber.md) |
| Hubungan antarbagian | [Matriks konsistensi](prompts/konsistensi.md) |
| Format dan tampilan | [Pemeriksaan visual](prompts/format.md) |
| Masukan pembimbing atau penguji | [Matriks revisi](prompts/create-revision-matrix.md) |

## Alat lokal

Gunakan Python 3.10 atau lebih baru. Jalankan dari akar repositori. Ganti `python` dengan `py` di Windows atau `python3` di Linux dan macOS sesuai instalasi.

```bash
python -m pip install -r requirements.txt
python scripts/agen.py cari "penelitian terdahulu"
python scripts/agen.py bab 3
python scripts/agen.py audit 02-proposal --tahap proposal
python scripts/agen.py audit 00-contoh/skripsi --tahap skripsi --bib 00-common/pustaka.bib
python scripts/agen.py audit 05-jurnal --tahap jurnal
python scripts/agen.py audit 00-output/skripsi.docx --tahap skripsi
python scripts/agen.py audit 00-output/skripsi.pdf --tahap skripsi
python scripts/agen.py revisi ai/examples/masukan.csv
```

Untuk naskah sendiri, arahkan perintah ke folder satu tahap atau satu berkas. Hasil ditulis ke terminal. Untuk menyimpan matriks, arahkan keluaran ke berkas baru di luar repositori. Format CSV mengikuti [contoh dua masukan](examples/masukan.csv). Nomor halaman revisi diisi setelah naskah terbaru diperiksa.

| Masukan | Yang diperiksa | Perlu ditinjau manusia |
|---|---|---|
| LaTeX dan BibTeX | Kunci sitasi, duplikat, perintah nocite, abstrak dalam lingkungan abstrak, isian contoh, daftar bernomor dan tabel kesimpulan | Kebenaran sumber, isi data, makro khusus, hubungan sebab akibat dan kesetaraan terjemahan |
| PDF teks | A4, tanda referensi gagal, sampel huruf dan kemungkinan pelanggaran margin samping | Hasil pindai, seluruh jarak, nomor halaman, posisi gambar serta tabel |
| Word | Ukuran kertas, margin bagian, properti eksplisit gaya Normal dan isian contoh | Pewarisan gaya, halaman aktual, daftar otomatis dan perubahan terlacak |
| CSV | Mempertahankan masukan dan memberi ID | Bukti pengerjaan dan keputusan penelaah |

Alat lokal membaca berkas tanpa mengunggah naskah. Pencarian menggunakan teks PDF dan tidak menjalankan OCR. Audit tidak memanggil layanan AI atau verifikasi DOI daring. Jumlah butir yang sama belum membuktikan keselarasan makna. Naskah yang tidak memunculkan peringatan masih memerlukan tinjauan. Jangan menghitung persentase kemiripan dari pemeriksaan ini.
