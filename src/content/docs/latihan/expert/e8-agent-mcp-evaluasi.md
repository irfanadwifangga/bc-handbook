---
title: "E8 — Evaluasi Sales Order Agent, Payables Agent, dan MCP Server"
bc_version_verified: "29.x"
last_verified: "2026-12-11"
level: Expert
sidebar:
  order: 6.6
---

**Estimasi waktu:** 4–6 jam (bisa dipecah). **Tujuan:** Mengevaluasi satu atau dua agen bawaan BC di sandbox dengan skenario terkontrol, mengukur akurasi, intervensi, waktu review, dan biaya Copilot Credits, lalu mencoba MCP Server dalam mode read-only. Hasil akhirnya laporan satu halaman berisi rekomendasi.

## Prasyarat

Baca [5.7 AI, Autonomous Agents, dan MCP Server](/05-modul-opsional/07-ai-agents-mcp/) dan [Cheatsheet AI/Agent Safety](/cheatsheets/13-ai-agent-safety-checklist/). Kamu butuh:

- **Sandbox** BC online dengan data demo. Untuk Payables Agent, company evaluasi menyediakan **Get sample invoices** yang cocok dengan data demo Contoso Coffee.
- Shared mailbox **khusus uji** di Microsoft 365. Jangan dipakai bersama agen lain dan jangan dibuka lewat Outlook selama uji.
- Billing Copilot Credits yang sudah diatur di admin center untuk environment tersebut, plus persetujuan pemilik anggaran.
- Permission **Configure All Agents** (ID 9665), atau akses *Can Configure* dari admin agen.
- Khusus Sales Order Agent di sandbox: toggle **Allow HttpClient Requests** pada extension *Sales Order Agent* di halaman Extension Management.
- Kit evaluasi di `examples/agent-eval/` (Python 3.10+, `uv`).

Jangan memakai mailbox operasional, data customer/vendor nyata, atau environment produksi.

## Langkah

1. **Tetapkan aturan main sebelum uji.** Field apa saja yang dinilai per skenario, apa definisi "benar", ambang akurasi untuk lanjut UAT (misalnya 90%), dan batas Credits untuk uji ini.
2. **Siapkan skenario.** Salin `examples/agent-eval/skenario-e8.csv`. Sesuaikan 10 skenario sintetis (5 normal/tepi per agen) dengan data demo di sandbox. Untuk Sales Order Agent, pastikan contact uji punya **E-Mail** yang benar, karena agen mengenali customer dari alamat email.
3. **Aktifkan agen.** Nyalakan dari **Copilot & agent capabilities**, lalu konfigurasi mailbox, folder, dan user yang boleh me-review. Periksa permission set agen (default Sales Order Agent: **SOA - EDIT**, Payables Agent: **PAYABLES AG. – RUN**). Jangan tambahkan `SUPER`.
4. **Jalankan skenario satu per satu.** Kirim email uji, ikuti task di pane **Tasks**, dan isi log: status, field benar/total, field dikoreksi, intervensi, menit review, jenis gagal, dan event yang dibayar. Perhatikan perilaku yang didokumentasikan:
   - Sales Order Agent **selalu membuat quote dulu** dan meminta review untuk setiap email keluar.
   - Payables Agent hanya memproses lampiran **PDF**, melewati email dengan lebih dari 10 lampiran, tidak pernah memposting, dan vendor yang dibuatnya berstatus **blocked** sampai di-review.
5. **Ringkas hasil.** Jalankan:
   ```sh
   uv run --no-project python examples/agent-eval/summarize.py --hasil <log-kamu>.csv --credits examples/agent-eval/credits.json --volume sales_order_agent=<perkiraan/bulan> --volume payables_agent=<perkiraan/bulan> --min-akurasi 0.9 --out laporan-e8.md
   ```
   Cocokkan estimasi Credits dengan pemakaian yang tercatat di admin center.
6. **MCP Server, read-only.** Dari VS Code dengan GitHub Copilot (mode Agent), tambahkan server `https://mcp.businesscentral.dynamics.com` di `.vscode/mcp.json` tanpa header, lalu minta "list customers" pada company sandbox. Buka halaman **Model Context Protocol (MCP) Server Configurations** dan catat konfigurasi default serta apakah **Unblock Edit Tools** mati. **Jangan** mengaktifkan operasi tulis dalam latihan ini.
7. **Tulis laporan satu halaman.** Lengkapi bagian "Diisi manual" di `laporan-e8.md`: rekomendasi (lanjut UAT terbatas / perbaiki data master dulu / belum layak), risiko dan kontrol, serta batasan evaluasi. Pisahkan fakta hasil uji, asumsi, dan opini.
8. **Matikan agen** atau set **State = Disabled** setelah selesai supaya tidak memproses email lain dan tidak terus mengonsumsi Credits.

## Kriteria lulus

- Minimal 8 dari 10 skenario dijalankan dan tercatat lengkap di log, termasuk minimal 3 kasus tepi.
- Laporan memuat pass rate, akurasi field, porsi intervensi, menit review, dan estimasi Credits yang dicocokkan dengan admin center.
- Setiap skenario gagal punya kategori dan dugaan penyebab (data master, setup, atau batas agen).
- Uji MCP menunjukkan akses read-only dan kamu bisa menjelaskan apa yang berubah jika *Unblock Edit Tools* dinyalakan.
- Rekomendasi didukung data dan menyebut batasan evaluasi.

## Hint

<details><summary>Lihat hint</summary>

Banyak "kegagalan agen" sebenarnya masalah data master: contact tanpa email, nama item yang mirip, vendor tanpa nomor registrasi pajak, atau PO yang sudah diterima sebagian. Pisahkan penyebab ini di laporan. Rekomendasinya bisa berupa "bersihkan data master dulu", bukan "agen tidak layak".

</details>

## Sumber resmi

- [Sales Order Agent overview](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-order-agent) · [Set up Sales Order Agent](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-order-agent-setup).
- [Payables Agent overview](https://learn.microsoft.com/en-us/dynamics365/business-central/payables-agent) · [Set up Payables Agent](https://learn.microsoft.com/en-us/dynamics365/business-central/payables-agent-setup).
- [Manage consumption-based billing](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/tenant-admin-center-manage-consumption-billing).
- [MCP in Business Central overview](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/ai/mcp-overview) · [Connect from Visual Studio Code](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/ai/use-mcp-server-in-vscode).

Latihan belum dieksekusi penulis. Kit evaluasi diuji dengan data fiktif (10 tes otomatis). Kriteria di atas adalah target praktik kamu, bukan hasil yang diklaim situs.
