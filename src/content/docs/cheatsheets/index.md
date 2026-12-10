---
title: Cheatsheets
bc_version_verified: "29.x"
last_verified: "2026-12-04"
sidebar:
  order: 0
---

Dua puluh empat cheatsheet disusun dalam empat kategori: **Operasional & Setup**, **Business Analysis & Rilis**, **Integrasi & API**, serta **AL Developer** (#01–#10, #12–#25). Padanan butir #11 (Glosarium ID ↔ EN) tersedia di halaman [Glosarium](/glosarium/). Gunakan contoh hanya di sandbox CRONUS; verifikasi sandbox tetap diperlukan untuk kode AL, signature event, dan nomor objek lokal.

## Operasional & Setup

- [Navigasi & Shortcut](./01-navigasi-shortcut/) — shortcut Windows (`Alt+Q`, `Ctrl+Alt+F1`, `Ctrl+O`), filter, personalisasi, dan Excel.
- [Alur Dokumen](./02-alur-dokumen/) — tahapan Quote → Order → Ship/Receive → Invoice, retur, dan apply pembayaran.
- [Ledger Entries Map](./03-ledger-entries-map/) — pemetaan pertanyaan bisnis ke G/L, subledger, Item/Value, Bank, dan FA Ledger.
- [Posting Groups Matrix](./04-posting-groups-matrix/) — kombinasi General, VAT, Customer/Vendor, Inventory, dan Bank Posting Groups.
- [Setup Checklist](./06-setup-checklist/) — urutan kerja awal company demo dari konteks hingga uji transaksi.
- [Configuration Worksheet / RapidStart](./14-configuration-worksheet/) — alur inisialisasi company baru; latihan terkait [M9](/latihan/intermediate/m9-rapidstart/).
- [Pre-Upload Data Checklist](./24-pre-upload-data/) — 12 pemeriksaan file Excel/CSV sebelum Import ke Configuration Package; latihan [M11](/latihan/intermediate/m11-rapidstart-precheck/).
- [Cutover Saldo Awal](./23-cutover-saldo-awal/) — urutan posting saldo awal G/L non-kontrol, subledger, bank, stok, dan FA via akun Suspense.
- [Pre-Posting Checklist](./07-pre-posting-checklist/) — sepuluh titik pemeriksaan transaksi sebelum melakukan Post dan Preview Posting.
- [Troubleshooting Error Umum](./05-troubleshooting-error/) — pola gejala error posting, dimension, No. Series, permission, hingga HTTP 401/403.
- [Nomor Objek Penting](./08-nomor-objek-penting/) — daftar ID tabel master, dokumen, ledger, dan codeunit posting standar BC.

## Business Analysis & Rilis

- [Process Mapping](./16-process-mapping/) — elemen flowchart/swimlane, as-is/to-be, dan contoh Order-to-Cash; latihan [E1](/latihan/expert/e1-process-mapping/).
- [Gap-Fit Analysis Template](./15-gap-fit-analysis/) — delapan kolom matriks, status hipotesis, dan review solusi; latihan [E2](/latihan/expert/e2-gap-fit/).
- [Release & Upgrade Checklist](./12-release-upgrade-checklist/) — checklist upgrade Wave 1/2, fitur mandatory, dan uji kompatibilitas.
- [AI/Agent Safety Checklist](./13-ai-agent-safety-checklist/) — checklist human review, permission minimal, audit log, Copilot Credits, privasi data, dan evaluasi akurasi agen BC 29.x.

## Integrasi & API

- [API & OData](./09-api-odata/) — endpoint, query, ETag, retry, dan posting; praktik [E4–E6](/latihan/expert/).
- [Power Automate × BC](./25-power-automate/) — trigger/action connector V3, batasan (1.000 record/30 detik, throttling, 8 MB), pola Try/Catch, dan ekspresi; latihan [M12](/latihan/intermediate/m12-power-automate/).
- [AL untuk Integrasi](./10-al/) — ringkasan extension/API, status Belum dikompilasi; contoh entity demo pada [modul 3B.6](/03-expert/integrasi-api/06-custom-api/).

## AL Developer

- [AL Project & app.json](./17-al-project/) — manifest, target runtime, dan siklus kerja sandbox.
- [AL Sintaks & Tipe Data](./18-al-syntax/) — tipe, scope, kontrol alur, dan validasi; snippet belum dikompilasi.
- [AL Record & Filter](./19-al-record-filter/) — Get/Find, SetRange/SetFilter, CalcFields, dan SetLoadFields.
- [AL Event & Pola Ekstensi](./20-al-event-pola/) — kerangka EventSubscriber, IsHandled, dan ErrorInfo.
- [AL Testing & Debugging](./21-al-testing-debugging/) — test codeunit, handler, dan query telemetri KQL.
- [AL Upgrade & Release](./22-al-upgrade-release/) — Install/Upgrade codeunit, ObsoleteState, dan verifikasi wave.
