---
title: "Modul Opsional & Lanjutan"
bc_version_verified: "29.x"
last_verified: "2026-12-02"
level: Expert
sidebar:
  order: 0
---

Bagian ini berisi delapan modul opsional dan lanjutan untuk kebutuhan implementasi di luar modul inti [Basic](/01-basic/) dan [Intermediate](/02-intermediate/). Pelajari sesuai domain proyek, skenario analisis gap-fit, atau rencana integrasi AI di lingkungan kerja kamu.

1. [5.1 Manufacturing: BOM, Routing, dan Production Order](./01-manufacturing/)
2. [5.2 Warehouse Management: Location, Bin, dan Directed Put-away & Pick](./02-warehouse/)
3. [5.3 Service Management: Service Item, Order, Contract, dan Dispatch](./03-service-management/)
4. [5.4 Projects (Jobs): Task, Planning Lines, dan WIP](./04-projects-jobs/)
5. [5.5 Cost Accounting, Intercompany, dan Consolidation](./05-cost-accounting-consolidation/)
6. [5.6 Lokalisasi Indonesia di Atas W1](./06-lokalisasi-indonesia/)
7. [5.7 AI, Autonomous Agents, dan MCP Server](./07-ai-agents-mcp/)
8. [5.8 Microsoft Fabric dan data Business Central](./08-microsoft-fabric/)

## Cakupan lisensi dan lingkungan uji

- **Lisensi Premium:** Modul **Manufacturing** dan **Service Management** membutuhkan lisensi **Dynamics 365 Business Central Premium** serta pengaturan `Experience = Premium` pada halaman **Company Information**.
- **Lokalisasi Indonesia:** Indonesia tidak memakai paket lokalisasi bawaan Microsoft; implementasi berjalan di atas versi **International (W1)** ditambah aplikasi lokalisasi mitra resmi dari Microsoft Marketplace (AppSource) atau PTE.
- **Evaluasi AI & MCP:** Uji fitur Copilot, agen otonom, Agent Designer (Preview), dan Business Central MCP Server menggunakan data sintetis di sandbox **CRONUS** serta rujuk [Cheatsheet AI/Agent Safety](/cheatsheets/13-ai-agent-safety-checklist/).

:::caution[Verifikasi sandbox]
Ketersediaan halaman, field, fitur region/bahasa, status **Premium Experience**, serta skema pajak lokal sangat bergantung pada jenis lisensi, region tenant, dan ekstensi mitra di environment masing-masing. Selalu uji pada sandbox **CRONUS** sebelum menerapkan konfigurasi di production.
:::

Seluruh ringkasan modul di folder ini diverifikasi terhadap dokumentasi resmi Microsoft Learn untuk Business Central 29.x pada 2 Desember 2026 tanpa eksekusi langsung pada tenant produksi.
