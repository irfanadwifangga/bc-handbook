# Pre-check data master sebelum RapidStart

Script kecil untuk memeriksa CSV master data **sebelum** di-import ke Configuration Package. Tujuannya memindahkan error yang biasanya baru muncul di **Show Error** / **Apply Package** ke tahap persiapan data, saat file masih mudah diperbaiki.

Materi pendamping: [2.8b RapidStart di lapangan](/02-intermediate/08b-rapidstart-kendala-lapangan/) · Cheatsheet [#24 Pre-Upload Data](/cheatsheets/24-pre-upload-data/) · Latihan [M11](/latihan/intermediate/m11-rapidstart-precheck/).

## Isi folder

| File | Fungsi |
| --- | --- |
| `precheck.py` | Script pemeriksa. Hanya standard library Python 3.10+, tidak ada koneksi ke BC, tidak mengubah file. |
| `rules.json` | Aturan per kolom: tipe, panjang maksimum, wajib, relasi ke tabel induk, dimensi, dan aturan lookup antar tabel. |
| `sample-data/` | Data fiktif dengan error yang **sengaja ditanam** untuk kelima kategori. `vendors.csv` sengaja memakai pemisah `;` seperti CSV dari Excel berlocale Indonesia. |
| `sample-data/reference/` | Daftar kode yang dianggap sudah ada di company (Layer 1–2), nilai dimensi, dan FA Subclass. |
| `test_precheck.py` | 12 tes `unittest`. |

## Menjalankan

Dari root proyek:

```sh
uv run --no-project python examples/rapidstart/precheck.py --rules examples/rapidstart/rules.json --data examples/rapidstart/sample-data
uv run --no-project python -m unittest discover -s examples/rapidstart -p "test_*.py" -v
```

Exit code: `0` = tidak ada ERROR, `1` = ada ERROR, `2` = file/aturan tidak bisa dibaca atau relasi antar tabel melingkar.

Laporan dikelompokkan ke lima kategori yang sama dengan halaman 2.8b:

| # | Kategori | Contoh yang ditangkap |
| --- | --- | --- |
| 1 | Mapping & dimensi | Nilai dimensi tertukar grup, kolom dimensi wajib kosong, nilai bukan milik dimensi tersebut |
| 2 | Tipe & template item | Opsi `Type` tidak valid; item `Service`/`Non-Inventory` ditandai INFO untuk direview |
| 3 | Format & panjang data | Overflow panjang teks, email tidak valid, `#N/A` dan error Excel lain, primary key duplikat |
| 4 | Fixed Asset & depreciation | Tanggal berupa angka serial Excel, opsi metode penyusutan salah, FA Class ≠ class milik Subclass, FA Posting Group beda dari default Subclass |
| 5 | Relasi & urutan upload | Kode tidak ada di master induk, spasi di awal/akhir kode, urutan upload induk → anak |

## Memakai untuk data sendiri

1. Export template dari **Configuration Package** (Export to Excel) supaya header kolom sama persis dengan struktur BC. Isi data, lalu simpan **tiap sheet** sebagai CSV UTF-8.
2. Export daftar kode yang sudah ada di company target (Posting Group, Payment Terms, Unit of Measure, dan lainnya) ke `reference/kode-referensi.csv` dengan kolom `Tabel,Code`.
3. Salin `rules.json`, sesuaikan nama file, kolom, dimensi, dan daftar nilai yang diizinkan.
4. Jalankan script sampai **0 ERROR**, lalu baru Import ke package. Tetap baca **No. of Package Errors** di BC: script ini tidak menggantikan validasi BC (trigger `OnValidate`, permission, aturan extension).

### Verifikasi panjang field

Nilai `max_len` di `rules.json` adalah titik awal latihan, **bukan** daftar resmi. Panjang field bisa berbeda karena versi atau extension. Cara mengeceknya di sandbox kamu:

- Isi satu record uji dengan teks yang lebih panjang dari dugaan batasnya. Pesan error BC menyebut panjang yang diizinkan; catat angka itu di `rules.json`.
- Atau lihat definisi field di source AL (VS Code dengan symbol yang sudah di-download).

> ⚠️ Verifikasi: daftar opsi `Depreciation Method` dan `Type` di `rules.json` perlu dicocokkan dengan dropdown di sandbox kamu sebelum dipakai untuk data nyata.

## Batasan

- Tidak membaca file `.xlsx` langsung. Simpan sebagai CSV dulu supaya tidak butuh dependency.
- Pemeriksaan email bersifat praktis (menangkap typo umum), bukan validator lengkap.
- Format tanggal yang diterima diatur di `date_formats`. Format yang benar saat import tetap mengikuti pengaturan Region user BC yang melakukan import.
- Semua data di `sample-data/` fiktif. Jangan menaruh data pelanggan atau vendor nyata di repo ini.
