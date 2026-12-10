# Kit evaluasi agen BC (latihan E8)

Alat bantu untuk [latihan E8](/latihan/expert/e8-agent-mcp-evaluasi/): mencatat hasil uji **Sales Order Agent** dan **Payables Agent** di sandbox, lalu meringkasnya menjadi laporan Markdown satu halaman. Script hanya membaca CSV, tanpa koneksi ke BC.

## Isi folder

| File | Fungsi |
| --- | --- |
| `skenario-e8.csv` | Template 10 skenario sintetis (5 per agen, normal + kasus tepi). Kolom hasil masih kosong dan berstatus `Belum dijalankan`. |
| `contoh-hasil-fiktif.csv` | Contoh pengisian dengan angka **karangan** untuk mencoba script dan tes. **Bukan hasil uji nyata.** |
| `credits.json` | Tarif Copilot Credits per event dari dokumentasi Microsoft (diperiksa 2026-12-11). |
| `summarize.py` | Menghitung pass rate, akurasi field, porsi intervensi, menit review, estimasi Credits, dan proyeksi bulanan. |
| `test_summarize.py` | 10 tes `unittest`. |

## Menjalankan

```sh
uv run --no-project python examples/agent-eval/summarize.py --hasil examples/agent-eval/contoh-hasil-fiktif.csv --credits examples/agent-eval/credits.json --volume sales_order_agent=100 --volume payables_agent=100 --min-akurasi 0.9
uv run --no-project python -m unittest discover -s examples/agent-eval -p "test_*.py" -v
```

Tambahkan `--out laporan-e8.md` untuk menulis ke file. Exit code `2` berarti CSV atau argumen tidak valid; pesan error menyebut nomor barisnya.

## Mengisi log

Salin `skenario-e8.csv`, lalu setelah tiap skenario dijalankan isi:

| Kolom | Isi |
| --- | --- |
| `status` | `Pass`, `Fail`, `Blocked`, atau `Belum dijalankan`. |
| `field_total` / `field_benar` | Jumlah field yang dinilai (customer/vendor, item/akun, qty, UoM, harga, tanggal, nomor eksternal, dll.) dan yang benar **tanpa** koreksi. |
| `field_dikoreksi` | Field yang diubah reviewer sebelum konfirmasi. |
| `intervensi` | `ya` jika agen berhenti dan meminta bantuan atau reviewer harus memberi instruksi. |
| `menit_review` | Waktu reviewer dari membuka task sampai selesai. |
| `jenis_gagal` | Kategori singkat, misalnya `item ambigu`, `vendor tidak ditemukan`, `pajak salah`. |
| `events` | Event yang dibayar, dipisah `;`, dengan pengali `*N`. Contoh: `process_invoice;process_invoice_line*3`. Nama event ada di `credits.json`. |

## Batasan

- Akurasi field bergantung pada definisi "benar" yang kamu tetapkan sebelum uji. Tulis definisinya di laporan.
- Estimasi Credits memakai tarif per event di `credits.json`. Tagihan sebenarnya dicek di admin center dan Power Platform admin center.
- Sepuluh skenario sintetis belum cukup untuk menyimpulkan performa di produksi. Hasilnya hanya untuk memutuskan apakah layak lanjut ke UAT terbatas.
