---
title: "M11 — Pre-check data master RapidStart"
bc_version_verified: "29.x"
last_verified: "2026-12-11"
level: Intermediate
sidebar:
  order: 11
---

**Estimasi waktu:** 60–90 menit. **Tujuan:** Menemukan, menjelaskan, dan memperbaiki error master data **sebelum** Import ke Configuration Package, memakai data fiktif yang sengaja dirusak.

## Prasyarat

Baca [2.8b RapidStart di lapangan](/02-intermediate/08b-rapidstart-kendala-lapangan/) dan [Cheatsheet #24](/cheatsheets/24-pre-upload-data/). Repo bc-handbook ter-clone, `uv` terpasang. Bagian sandbox (langkah 6) opsional dan butuh company latihan kosong yang Layer 1–2-nya sudah tersedia, seperti di [M9](/latihan/intermediate/m9-rapidstart/).

## Langkah

1. Salin folder `examples/rapidstart/sample-data` ke folder kerja sendiri (misalnya `.codex-tmp/m11/`), supaya data contoh asli tetap utuh.
2. **Sebelum menjalankan script**, buka kelima CSV dan cari sendiri sebanyak mungkin error memakai Cheatsheet #24. Catat temuanmu per kategori. Langkah ini melatih mata, bukan cuma tool.
3. Jalankan pre-check pada salinanmu:
   ```sh
   uv run --no-project python examples/rapidstart/precheck.py --rules examples/rapidstart/rules.json --data .codex-tmp/m11
   ```
   Bandingkan laporannya dengan catatanmu. Error mana yang terlewat oleh mata? Adakah yang kamu temukan tapi tidak ditangkap script?
4. Perbaiki salinan file sumber per kategori, dengan keputusan yang bisa kamu jelaskan:
   - **Dimensi:** hapus nilai yang nyasar di `reference/dimension-values.csv`, lalu isi dimensi wajib yang kosong. Perhatikan `C-DEMO-006`: nilai `RELASI = 10` sempat lolos pemeriksaan master. Kenapa?
   - **Item:** perbaiki `Type` yang tidak valid. Untuk tiga item biaya, tulis satu kalimat alasan memilih `Service`, `Non-Inventory`, atau Item Charge.
   - **Format:** pecah alamat panjang ke dua field, pendekkan telepon, perbaiki email, ganti `#N/A` dengan kode yang benar, selesaikan duplikat.
   - **FA:** ubah angka serial menjadi tanggal, samakan FA Class dengan Subclass, putuskan FA Posting Group `FA-DEMO-002`.
   - **Relasi:** buang spasi di kode, tambahkan atau ganti kode yang tidak ada di referensi.
5. Ulangi langkah 3 sampai **0 ERROR**. WARNING boleh tersisa kalau kamu bisa menjelaskan kenapa memang disengaja.
6. *(Opsional, sandbox)* Buat package latihan berisi tabel Customer, export ke Excel, salin 3 customer hasil perbaikan, import, lalu cek **No. of Package Errors**. Ulangi dengan satu customer yang alamatnya sengaja dibuat terlalu panjang, dan catat pesan error BC beserta batas panjang yang disebutkan.

## Kriteria lulus

- Laporan pre-check pada salinanmu menunjukkan 0 ERROR.
- Untuk setiap kategori 1–5, kamu bisa menjelaskan **kenapa** error-nya terjadi, bukan cuma cara memperbaikinya.
- Ada catatan keputusan tipe untuk ketiga item biaya.
- *(Jika langkah 6 dijalankan)* pesan error overflow dari BC tercatat dan batas panjangnya dicocokkan dengan `rules.json`.

## Hint

<details><summary>Lihat hint</summary>

`C-DEMO-006` lolos karena nilai `10` memang terdaftar di dimensi `RELASI` (salah mapping di kategori 1). Begitu nilai asing itu dihapus dari daftar Dimension Value, baris customer tersebut ikut ditandai error. Inilah alasan nilai dimensi harus dibersihkan **sebelum** master lain diupload.

</details>

## Sumber resmi

- [Apply configuration packages](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/apply-company-configuration-packages).
- [About item types](https://learn.microsoft.com/en-us/dynamics365/business-central/inventory-about-item-types).
- [Use item charges to account for extra trade costs](https://learn.microsoft.com/en-us/dynamics365/business-central/payables-how-assign-item-charges).

Langkah 1–5 sudah diuji dengan data contoh (12 tes otomatis). Langkah 6 belum dieksekusi penulis di tenant BC; hasilnya adalah target praktik kamu. Jangan memakai data pelanggan atau vendor nyata.
