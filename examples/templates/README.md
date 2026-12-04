# Template Latihan BA, Gap-Fit, UAT & Impor Data CRONUS

Folder ini berisi template awal untuk latihan Business Analysis ([E2](/latihan/expert/e2-gap-fit/), [E3](/latihan/expert/e3-uat/)) dan capstone [Spreadsheet-to-BC](/latihan/expert/capstone-spreadsheet-to-bc/) di **CRONUS sandbox** BC 29.x.

## Daftar File

| File | Kegunaan | Catatan Penting |
| --- | --- | --- |
| `brd-ringkas.md` | Kerangka BRD 1–2 halaman untuk skenario perusahaan dagang demo (5 user) | Semua klaim/baseline masih berupa draft simulasi hingga disetujui owner |
| `gap-fit-matrix.csv` | Matriks 8 kolom sesuai Cheatsheet #15 (`ID` s.d. `Effort`) + 5 contoh baris | Tanda `?` berarti hipotesis awal; jangan isi `Fit` tanpa bukti sandbox |
| `uat-test-script.csv` | 5 skenario UAT (`UAT-01` s.d. `UAT-05`) sesuai latihan E3 | Kolom `Actual Result` dan `Status` wajib tetap `Belum dijalankan` sampai dieksekusi |
| `sample-customers.csv` | 3 data dummy Customer CRONUS untuk latihan API / RapidStart | Bebas data pelanggan nyata; gunakan sandbox terisolasi |
| `sample-vendors.csv` | 3 data dummy Vendor CRONUS untuk latihan API / RapidStart | Bebas data vendor nyata; gunakan sandbox terisolasi |
| `sample-items.csv` | 3 data dummy Item CRONUS (`Inventory` dan `Service`) | Memerlukan Unit of Measure & Posting Group terdaftar di company target |

## Cara Pakai di Sandbox CRONUS

1. **Pastikan environment adalah Sandbox** di Admin Center (bukan Production) dan pilih company demo **CRONUS** (atau company latihan kosong hasil *Copy Company*).
2. **Untuk jalur Business Analysis (E2–E3):**
   - Salin `brd-ringkas.md`, sesuaikan asumsi, tujuan terukur, dan stakeholder simulasi.
   - Lengkapi `gap-fit-matrix.csv` hingga 10 kebutuhan (`R01`–`R10`), lalu uji fitur standar di sandbox sebelum melepas tanda `?`.
   - Jalankan langkah pada `uat-test-script.csv` sesuai role masing-masing, isi `Actual Result`, bukti transaksi/ledger, dan status `Pass`/`Fail`/`Blocked`.
3. **Untuk jalur RapidStart / Impor API (M9 & Capstone Spreadsheet-to-BC):**
   - Pastikan prasyarat **Layer 1–2** (`Unit of Measure`, `Payment Terms`, `Country/Region`, `G/L Account`, dan `Posting Groups` + matriks setup-nya) sudah ada di company sandbox sebelum mengimpor `sample-customers.csv`, `sample-vendors.csv`, dan `sample-items.csv`.
   - Verifikasi kode referensi (misalnya `PCS`, `DOMESTIC`, `NET30`) terhadap daftar master di sandbox CRONUS target sebelum menjalankan import.
   - Untuk jalur API Python, jalankan mode **dry-run** dan validasi CSV terlebih dahulu menggunakan pola client di `examples/api/README.md`.

## Aturan Keamanan Data

- Jangan pernah memasukkan data pelanggan/perusahaan nyata, tenant ID, client secret, atau kredensial ke dalam file template maupun hasil ekspor latihan.
- Gunakan hanya kode demo dan akun sandbox CRONUS.
