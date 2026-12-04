# Business Requirements Document (BRD) Ringkas — Template Demo

> **Status dokumen:** Draft simulasi (belum disetujui owner)  
> **Target Environment:** Dynamics 365 Business Central 29.x — Sandbox CRONUS (`<ENV>`)  
> **Pemilik Proses (Simulasi):** `<Nama Role / Owner Simulasi>`  
> **Tanggal:** `YYYY-MM-DD`

---

## 1. Latar Belakang & Masalah Saat Ini (As-Is)

Perusahaan dagang demo (5 pengguna: Buyer, Manager, Warehouse, Finance, Auditor) saat ini mencatat transaksi pembelian, penjualan, dan stok menggunakan spreadsheet terpisah. Masalah utama yang diidentifikasi untuk dikonfirmasi pada observasi:

1. Bukti persetujuan (approval) Purchase Order tersebar di pesan instan dan sulit diaudit.
2. Penerimaan barang parsial dan tagihan vendor tidak sinkron secara real-time.
3. Pelacakan pelunasan utang/piutang dan dimensi departemen memakan waktu saat tutup buku bulanan.

## 2. Tujuan Bisnis Terukur

| ID | Tujuan | Indikator Keberhasilan (Target Demo) | Baseline Saat Ini |
| --- | --- | --- | --- |
| OBJ-01 | Kontrol persetujuan pembelian | 100% PO di atas batas nilai demo melewati workflow approval sebelum Release | `<Isi baseline>` |
| OBJ-02 | Akurasi penerimaan & tagihan parsial | Kuantitas Receipt, Invoice, dan stok Item Ledger cocok tanpa selisih manual | `<Isi baseline>` |
| OBJ-03 | Kepatuhan dimensi & akses audit | Dimensi `Department` terisi wajib pada akun uji; Auditor hanya memiliki akses baca | `<Isi baseline>` |

## 3. Ruang Lingkup (Scope)

### Dalam Ruang Lingkup (In-Scope)
- Master data demo: Customer, Vendor, Item (Inventory & Service), Chart of Accounts, Posting Groups, Dimensions, dan No. Series.
- Proses inti di CRONUS sandbox: Purchase-to-Pay (PO, Approval, Receipt Parsial, Invoice, Payment & Apply) dan Order-to-Cash dasar.
- Pelaporan standar: Aged Accounts Payable/Receivable dan Trial Balance.
- Impor master data demo via API v2.0 (untuk capstone) dari CSV tervalidasi.

### Di Luar Ruang Lingkup (Out-of-Scope)
- Integrasi host-to-host perbankan nyata dan pelaporan pajak produksi.
- Migrasi saldo historis multi-tahun dari sistem produksi.
- Pengembangan custom extension produksi atau deployment ke environment Production.

## 4. Pemangku Kepentingan & Role Sandbox

| Role Uji | Tanggung Jawab Utama di Sandbox | Prinsip Akses |
| --- | --- | --- |
| Buyer | Membuat master Vendor/PO dan mengajukan approval | Create/Edit Purchase Order |
| Manager | Meninjau, menyetujui, atau menolak PO di atas batas demo | Approval User Setup |
| Warehouse | Mencatat penerimaan barang parsial pada PO yang sudah Release | Post Receipt |
| Finance | Memposting Invoice, Payment Journal, Apply Entries, dan cek laporan | Posting Finance/AP/AR |
| Auditor | Meninjau G/L Entry, Ledger, dan laporan tanpa izin posting | Read-Only (Least Privilege) |

## 5. Kebutuhan Tingkat Tinggi (High-Level Requirements)

1. **R01–R02 (Master & Kontrol PO):** Vendor memiliki ID unik dan PO di atas batas demo wajib melewati approval.
2. **R03–R04 (Penerimaan & Penagihan Parsial):** Gudang menerima sebagian qty dan Finance menagih sesuai qty yang sudah diterima.
3. **R05–R07 (Pelunasan, Dimensi & Laporan):** Pembayaran diterapkan ke invoice yang tepat, dimensi `Department` wajib terisi, dan laporan cocok dengan ledger.
4. **R08–R10 (Keamanan & Gap Evaluasi):** Auditor dibatasi read-only; pengingat harian dan kode alasan PO dievaluasi dalam matriks Gap-Fit (`gap-fit-matrix.csv`).

## 6. Asumsi, Ketergantungan & Risiko

- **Asumsi:** Praktik dijalankan sepenuhnya pada sandbox CRONUS (`<ENV>`) dengan mata uang LCY dan setup pajak demo.
- **Ketergantungan:** Setup Layer 1–2 (G/L Account, Posting Groups, Dimensions, No. Series) harus selesai sebelum impor master data dan UAT.
- **Risiko:** Salah konfigurasi Posting Group menyebabkan error posting; role Permission Set terlalu longgar melanggar prinsip least privilege; payload API duplikat tanpa rekonsiliasi `externalKey` menimbulkan data ganda.

## 7. Keputusan Terbuka & Sign-Off

- Keputusan desain untuk kebutuhan berstatus `Workaround?` / `Gap-Custom?` menunggu review owner setelah bukti sandbox tersedia.
- **Status Sign-Off:** `Belum diminta` (diisi hanya setelah UAT selesai dan bukti transaksi dilampirkan).
