# Progress Tracker

> Update file ini setiap selesai satu fase. Format: checklist + commit message + tanggal.

---

## Ringkasan status terkini — 2026-12-07

- Konten Fase 5.0–5.9, seluruh track Expert (3A BA, 3B API, 3C Admin & DevOps berurut di sidebar), seluruh Jalur AL Developer (AL-1, AL-2, AL-3), **18 modul Intermediate** (termasuk **2.18 Migrasi saldo awal (Cutover)**, relasi Fixed Asset `5600`/`5612` & tabel error field RapidStart di `08-rapidstart.mdx` / `#14`), folder **`05-modul-opsional/`** (7 modul opsional + indeks), **5 halaman diagram Mermaid** terpasang dengan perbaikan kontras edge label, folder **`examples/templates/`** & **`examples/al/`**, serta **22 cheatsheet** terkelompok rapi di sidebar & indeks dalam 4 kategori (`Operasional & Setup`, `Business Analysis & Rilis`, `Integrasi & API`, `AL Developer`; `#01–#10`, `#12–#23`, dan `#11` di Glosarium), 35 latihan/capstone, glosarium, referensi, dan progress tracker (36 checkbox aktual) telah terpasang tanpa tautan rusak atau kebocoran data rahasia.
- U1–U6 selesai; `mermaid-loader.js` & `custom.css` terverifikasi merender 5 diagram SVG nyata (`08-rapidstart`, `18-cutover-saldo-awal`, `02-posting-groups`, `08-konsep-posting`, `03-process-mapping`) dengan kontras WCAG AA di dark & light mode, PDF A4 `#14` & `#23` masing-masing `1 halaman`, dan audit penuh lulus pada **720 tes Playwright** + **36 pemindaian Axe (0 violations)** (CLI `lighthouse` belum tersedia).
- `FlowPlayer`, `BCEcosystemDiagram` (SVG + Panzoom + fullscreen native), dan `ReferenceVideo` sudah tersedia. `public/favicon.svg` sudah dilacak Git. Konfigurasi deploy **Vercel** (`astro.config.mjs` dengan `SITE_URL` / `VERCEL_PROJECT_PRODUCTION_URL`, `docs/DEPLOYMENT.md`) serta panduan kompilasi sandbox AL (`docs/AL-SANDBOX-CHECKLIST.md` dan paket demo `examples/al/` berstatus `Belum dikompilasi`) sudah tersedia.
- Verifikasi terakhir: build **160 halaman** + Pagefind (`160 HTML files`), 3 tes Bun, 0 tautan internal/aset rusak di `dist/`, 0 rahasia kredensial/emoji/`⚠️` liar, dan **159 file konten** `.md/.mdx` memiliki metadata `bc_version_verified` 29.x & `last_verified` lengkap. Tidak ada push/deploy otomatis.
- Log di bawah bersifat historis: kalimat “belum dimulai” atau “menunggu persetujuan” pada entri lama merujuk waktu entri tersebut, bukan status terkini.

## Fase Pembangunan Situs

- [x] **5.0** — Inisialisasi Astro Starlight, struktur folder, docs/PROGRESS.md, build lokal
- [x] **5.1** — Design tokens, landing page, search, dark mode, komponen inti, docs/DESIGN.md
- [x] **5.2** — Level 0 Orientasi
- [x] **5.3** — Cheatsheet #1–#7 (navigasi, alur dokumen, ledger, posting group, error, setup, pre-posting)
- [x] **5.4** — Level 1 Basic (modul 1.1–1.8) + latihan B1–B8
- [x] **5.5** — Level 2 Intermediate + cheatsheet #14 (RapidStart) + latihan M1–M10
- [x] **5.6** — Level 3 Track 3A (Business Analysis) + cheatsheet #15–#16 + latihan E1–E3
- [x] **5.7** — Track 3B (API) + cheatsheet API & AL + latihan E4–E6 + capstone
- [x] **5.7a** — AL-1 Fundamentals + cheatsheet #17–#18 + latihan AL1–AL3
- [x] **5.7b** — AL-2 Intermediate + cheatsheet #19–#20 + latihan AL4–AL6
- [x] **5.7c** — AL-3 Advanced + cheatsheet #21–#22 + latihan AL7–AL9 + capstone AL
- [x] **5.8** — Glosarium, referensi, release checklist, progress tracker component
- [x] **5.9** — Audit: link rusak, `last_verified`, data rahasia, uji mobile

## Log

### Pengurutan Sidebar Expert (3A, 3B, 3C) — 2026-12-07

- **`astro.config.mjs`:** Mengubah grup `Expert` dari `autogenerate` (yang sebelumnya mengurutkan folder berdasarkan abjad sehingga `admin-devops` muncul sebelum `business-analysis`) menjadi daftar subgrup eksplisit: `Expert` → `Business Analysis` → `Integrasi & API` → `Admin & DevOps` tanpa mengubah URL.
- **Penomoran `3D` → `3C`:** Memperbarui judul dan penomoran di `src/content/docs/03-expert/admin-devops/` (`index.md`, `01`–`05` menjadi `3C.1`–`3C.5`), `src/content/docs/03-expert/index.md`, dan rujukan di `src/content/docs/cheatsheets/13-ai-agent-safety-checklist.mdx`.
- **Verifikasi nyata:** `REMAINING_3D: 0`, `git diff --check` exit `0`, `bun test` (`3 pass`), `bun run build` (`160` halaman + Pagefind), cek sidebar Brave (`EXPERT_SIDEBAR`: `Business Analysis` 3A.1–3A.9 → `Integrasi & API` 3B.1–3B.8 → `Admin & DevOps` 3C.1–3C.5), dan PDF A4 `13-ai-agent-safety-checklist` (`pages=1`).
- Commit message: `fix: order Expert sidebar tracks as 3A, 3B, 3C`

### Cutover Saldo Awal, Relasi RapidStart FA, Diagram Mermaid & Template Examples — 2026-12-04

- **Modul 2.18 Cutover Saldo Awal & Cheatsheet #23 (`cutover-guide`, #93):** Menambahkan `src/content/docs/02-intermediate/18-cutover-saldo-awal.mdx` (template 7 seksi + `<CheatBox>` 3 kelompok + diagram alur Mermaid + prinsip *Opening Balance / Suspense Account* `netto = 0` + urutan 7 langkah cutover dan penguncian `Direct Posting = false`) serta `src/content/docs/cheatsheets/23-cutover-saldo-awal.mdx` (ringkas 1 halaman A4). Memperbarui `src/content/docs/02-intermediate/index.md` (18 modul), `src/content/docs/02-intermediate/06-fixed-assets-periodic.mdx` (rujukan cutover FA), `astro.config.mjs` (grup **Operasional & Setup**), `src/content/docs/cheatsheets/index.md`, dan `src/content/docs/index.mdx` (**22 Cheatsheets**).
- **Relasi RapidStart Fixed Asset & Error Field (`rapidstart-fa`, #94):** Memperbarui `src/content/docs/02-intermediate/08-rapidstart.mdx` dan `src/content/docs/cheatsheets/14-configuration-worksheet.mdx` dengan dependensi tabel `Fixed Asset (5600)` / `FA Depreciation Book (5612)` beserta setup Layer 2 (`5606`–`5611`), diagram Mermaid terbaru, dan tabel **Troubleshooting Error Field RapidStart** (`Show Error`).
- **Diagram Mermaid & Perbaikan Kontras (`mermaid-docs` #91 & `mermaid-contrast` #100):** Menambahkan 3 diagram Mermaid baru pada `src/content/docs/02-intermediate/02-posting-groups.mdx`, `src/content/docs/01-basic/08-konsep-posting.mdx`, dan `src/content/docs/03-expert/business-analysis/03-process-mapping.mdx`. Memperbaiki kontras edge label Mermaid di mode gelap pada `src/scripts/mermaid-loader.js` (`edgeLabelBackground`, `clusterBkg`, `textColor`, `nodeBorder`) dan `src/styles/custom.css` (`.bc-mermaid-wrapper .labelBkg`, `.edgeLabel`).
- **Paket Template BA & Contoh AL (`examples-kit`, #92):** Menambahkan `examples/templates/` (7 file: `README.md`, `brd-ringkas.md`, `gap-fit-matrix.csv`, `uat-test-script.csv`, `sample-customers.csv`, `sample-vendors.csv`, `sample-items.csv`) dan `examples/al/` (9 file proyek demo `MYP` berstatus `Belum dikompilasi` dengan placeholder `<TENANT_ID>`, `<ENV>`, `<APP_ID_GUID>`), serta menautkannya di `src/content/docs/referensi.md` dan `src/content/docs/latihan/expert/capstone-spreadsheet-to-bc.md`.
- **Verifikasi nyata (`ui-audit-4` #102 & `verifier-4` #103):** `bun test` (`3 pass, 0 fail`); `bun run build` (`160` halaman + Pagefind `160 HTML files`); Playwright E2E penuh via Node + Brave (`720 passed, 0 failed` di 4 project); Axe + render SVG Mermaid pada 5 halaman (`36/36` cek di `ui-audit-4` & `20/20` cek ulang di `verifier-4` → `0 violations`, `0` console/page error, `0` horizontal overflow); PDF A4 `#14` & `#23` (`pages=1`); `0` secret, `0` emoji/`⚠️`, `0` broken internal links di `dist/`, dan `git diff --check` exit `0`.
- **Batas uji:** `examples/al/` berstatus `Belum dikompilasi` terhadap symbols/sandbox BC 29.x, prosedur cutover/template belum dieksekusi langsung di tenant sandbox BC, dan CLI `lighthouse` belum terpasang.
- Commit message: `feat: add cutover guide, rapidstart FA deps, mermaid diagrams, and example kits`

### Relasi Setup Master Data, Modul 2.17, Modul Opsional & Reorganisasi Cheatsheets — 2026-12-02

- **Peta urutan setup & dependensi master data (`rapidstart-deps`, #74):** `src/content/docs/02-intermediate/08-rapidstart.mdx` diperbarui dengan panduan urutan Layer 1–4 beserta ID tabel, penjelasan `Processing Order`, batas `Get Related Tables`, risiko `Create Missing Codes`, `Validate Field` vs `Skip Table Triggers`, cara cek `No. of Package Errors`, serta diagram alur `mermaid`. Ringkasan Layer 1–4 ditambahkan ke `src/content/docs/cheatsheets/14-configuration-worksheet.mdx`, dan tautan prasyarat ditambahkan ke `src/content/docs/01-basic/02-master-data.mdx` serta `src/content/docs/latihan/intermediate/m9-rapidstart.md`.
- **Modul 2.17 Penagihan dan arus kas (`inter-217`, #72):** Menambahkan `src/content/docs/02-intermediate/17-penagihan-arus-kas.mdx` (7 seksi + `<CheatBox>` 3 kelompok + 6 tautan Microsoft Learn untuk Reminders, Finance Charge Memos, dan Cash Flow Forecast) dan memperbarui `src/content/docs/02-intermediate/index.md` menjadi tujuh belas modul serta menautkan Intercompany/Consolidation ke `/05-modul-opsional/05-cost-accounting-consolidation/`.
- **Modul Opsional (`opt-modules`, #73):** Menambahkan folder `src/content/docs/05-modul-opsional/` (`index.md` dan `01`–`07`: Manufacturing, Warehouse, Service Management, Projects/Jobs, Cost Accounting & Consolidation, Lokalisasi Indonesia, serta AI, Agents & MCP Server) dengan template 7 seksi + `<CheatBox>` 3 kelompok, serta memperbarui `src/content/docs/index.mdx` dan `AGENTS.md`.
- **Reorganisasi sidebar & indeks Cheatsheets (`cheatsheet-org`, #71):** Menambahkan `{ label: 'Modul Opsional', items: [{ autogenerate: { directory: '05-modul-opsional' } }] }` di `astro.config.mjs`, mengelompokkan `Cheatsheets` menjadi `Ringkasan Cheatsheets` + 4 subgrup (`Operasional & Setup`, `Business Analysis & Rilis`, `Integrasi & API`, `AL Developer`) tanpa mengubah slug/URL, menyelaraskan `src/content/docs/cheatsheets/index.md` ke 4 kategori tersebut, dan menyeragamkan judul `src/content/docs/cheatsheets/12-release-upgrade-checklist.mdx` menjadi `"Release & Upgrade Checklist"`.
- **Perbaikan `ProgressChecklist.astro` (`fix-tracker`, #70):** Menyelaraskan penghitung awal `#bc-overall-counter` ke `0/36 selesai (0%)` dan mengganti `totalItems = 35` dengan `checkboxes.length` (`36` item aktual).
- **Verifikasi nyata (`ui-audit-3` #78 & `verifier-3` #79):** `bun test` (`3 pass, 0 fail`); `bun run build` (`158` halaman + Pagefind `158 HTML files`); Playwright E2E penuh via Node + Brave (`712 passed, 0 failed` di 4 project); Axe 18 pemindaian light & dark (`0 violations`); diagram Mermaid SVG ter-render nyata di `/02-intermediate/08-rapidstart/` (`svgCount: 1`, `0` console/page error); uji PDF A4 `#14` & `#12` (`pages=1`); `157/157` dokumen valid skema; `0` secret, `0` emoji/`⚠️` di `src/`, `0` broken internal links, `0` hex/px hardcoded di `src/components/`, dan `git diff --check` exit `0`.
- **Batas uji:** `02-intermediate/index.md` masih bertanggal `last_verified: "2026-11-18"`, CLI `lighthouse` belum terpasang, dan 36 file `Belum dikompilasi` tetap memerlukan sandbox BC 29.x milik pengguna.
- Commit message: `feat: add master data setup dependencies, optional modules, and organized cheatsheets`

### Track Admin & DevOps, Cheatsheet #13, Cetak A4 21/21, Perbaikan Mermaid/Token & Siap Vercel — 2026-12-02

- **Track 3D Admin & DevOps & Cheatsheet #13 (`content-opt`, #53):** Menambahkan `src/content/docs/03-expert/admin-devops/` (`index.md`, `01-admin-center.mdx` s.d. `05-observability-kql.mdx`; `.gitkeep` dihapus) dengan template 7 seksi, `<CheatBox>`, `level: Expert`, `bc_version_verified: "29.x"`, `last_verified: "2026-12-02"`, serta `src/content/docs/cheatsheets/13-ai-agent-safety-checklist.mdx` (`.bc-cheatsheet`, `tableOfContents: false`). Indeks `03-expert/index.md`, `cheatsheets/index.md`, dan `index.mdx` diperbarui ke **21 cheatsheet** (`#11` ada di `/glosarium/`).
- **Pemadatan cetak A4 (`cheatsheet-print`, #51):** Cheatsheet `#12`, `#19`, `#20`, `#21`, dan `#22` dipadatkan hingga seluruh **21/21 cheatsheet** terbukti tercetak **1 halaman A4**.
- **Perbaikan Mermaid & token (`tech-fix`, #52):** `src/scripts/mermaid-loader.js` membaca nilai aktual CSS custom property via `getComputedStyle` dengan fallback hex per tema serta `MutationObserver` untuk toggle `data-theme`; `src/styles/custom.css` menambah 4 token komponen (`--bc-touch-target`, `--bc-checkbox-size`, `--bc-diagram-btn-size`, `--bc-diagram-pill-text`, `@media print` tetap utuh); `ProgressChecklist.astro` dan `BCEcosystemDiagram.astro` dibersihkan dari hex/px/`--sl-*` hardcoded.
- **Konfigurasi Vercel & panduan sandbox (`docs-deploy`, #50):** `astro.config.mjs` mendukung `site` opsional via `SITE_URL` atau fallback `'https://' + VERCEL_PROJECT_PRODUCTION_URL` (lokal tanpa env membiarkan `site` tidak disetel); `docs/DEPLOYMENT.md`, `docs/AL-SANDBOX-CHECKLIST.md` (36 file `Belum dikompilasi`), dan tautan di `docs/DEVELOPMENT.md` ditambahkan.
- **Penyesuaian E2E (`ui-audit-2`, #49):** `e2e/layout.ui.ts:21` menghapus `/03-expert/admin-devops/` dari daftar route 404.
- **Verifikasi nyata (`ui-audit-2` #57 & `verifier-2` #58):** `bun test` lulus (`3 pass, 0 fail`); `bun run build` lulus (`149 page(s) built`, Pagefind `149 HTML files`); Playwright E2E + Axe penuh lulus (`676 passed`, `0 failed`); spot-check Axe pada route baru & utama (`0 violations`); cetak PDF A4 `21/21` (`PDF_COUNT=21`, `PDF_NON_ONE=0` di `.codex-tmp/pdfs/`); `148/148` file konten bermetadata lengkap; `0` secret/emoji/`⚠️`/broken internal links; `0` hex/px hardcoded di `src/components/`; `mermaid-loader.js` teruji di Brave via injeksi `.mermaid` + `astro:page-load` & toggle tema (`0` error konsol); `astro.config.mjs` teruji untuk `local_unset`, `SITE_URL`, dan `VERCEL_PROJECT_PRODUCTION_URL`; `git diff --check` exit `0`; port `4323`, `4327`, `4329` bebas.
- **Batas uji:** belum ada blok Mermaid statis di konten saat ini sehingga verifikasi Mermaid memakai injeksi DOM; 36 file `Belum dikompilasi` tetap memerlukan kompilasi & uji sandbox BC 29.x oleh pemilik (`docs/AL-SANDBOX-CHECKLIST.md`); temuan non-blokir pre-existing pada `ProgressChecklist.astro:9,328` (`totalItems = 35` sementara jumlah checkbox aktual `36`).
- Commit message: `feat: add admin/devops track, cheatsheet #13, vercel/AL guides, and fix print/mermaid/tokens`

### Hasil U6, Cheatsheet #08, Sinkronisasi Docs & Verifikasi AL — 2026-12-01

- **Cheatsheet #08 (`src/content/docs/cheatsheets/08-nomor-objek-penting.mdx`) & indeks:** Ditambahkan cheatsheet #08 siap cetak 1 halaman A4 berisi 15 objek standar BC 29.x, panduan verifikasi Page Inspection (`Ctrl+Alt+F1`) & AL Explorer, rentang ID standar, dan 4 tautan resmi Microsoft Learn. Indeks `src/content/docs/cheatsheets/index.md` dan `src/content/docs/index.mdx` diselaraskan sebagai `20 Cheatsheets`.
- **Verifikasi AL-2 & AL-3:** 15 penanda di 12 file modul `al-2-intermediate/` dan `al-3-advanced/` diverifikasi terhadap dokumentasi resmi Microsoft Learn (BC 29.x / 2026 wave 2), penanda `⚠️` mentah dihapus, catatan `:::caution[Verifikasi sandbox/symbols]` ditambahkan bila perlu cek symbols lokal, dan semua `:::caution[Belum dikompilasi]` dipertahankan.
- **Sinkronisasi dokumen panduan:** `docs/DESIGN.md` (Bagian 2, 4.11, Lampiran A U6), `AGENTS.md` (Jalur AL Developer aktif/prioritas), dan `docs/PROGRESS.md` (ringkasan atas + status `public/favicon.svg`) diselaraskan dengan implementasi aktual (`FlowPlayer` + `BCEcosystemDiagram` dengan `@panzoom/panzoom` & Fullscreen API native).
- **Perbaikan aksesibilitas (Axe):** `src/components/ProgressChecklist.astro` menambahkan `aria-label="Progres penyelesaian latihan"` pada `#bc-progress-bar-wrap`; `src/scripts/scrollable-tables.js` dipasang lewat tag `<script>` terpisah di `src/components/Footer.astro` untuk memberi `tabindex="0"` hanya pada `.sl-markdown-content table` yang overflow horizontal.
- **Verifikasi nyata:** `bun test` lulus (3 pass, 0 fail); `bun run build` lulus (142 halaman statis + Pagefind 142 file HTML); Playwright E2E penuh lulus `652 passed (0 failed)` via `node node_modules/@playwright/test/cli.js test` (Brave, port 4323 berhenti bersih); spot-check Axe WCAG 2A/AA & 2.1A/AA pada `/`, `/00-orientasi/01-ekosistem-alur-kerja/`, dan `/cheatsheets/08-nomor-objek-penting/` menghasilkan `0 violations`; cetak PDF A4 nyata meluluskan 15/20 cheatsheet 1 halaman (`08` 1 halaman; pre-existing `12, 19, 20, 22` = 2 halaman dan `21` = 3 halaman karena panjang konten); `0` secret/token, `0` emoji/tanda mentah di `src/`, `0` tautan internal rusak, dan `141/141` file konten memiliki metadata lengkap.
- **Batas uji:** CLI `lighthouse` tidak terpasang (`PATH: None`) sehingga skor Lighthouse mobile landing belum diukur; `bunx playwright test` gagal resolusi modul di Bun sehingga dijalankan lewat Node.
- Commit message: `docs: add cheatsheet #08, sync docs, verify AL notes, and complete U6 audit`

### Penyelarasan Grid Diagram & Fullscreen Native — 2026-11-19

- **BCEcosystemDiagram (`src/components/BCEcosystemDiagram.astro`):** Seluruh baris kartu diselaraskan secara simetris rata kiri-kanan (`x=40` s.d. `x=980`, total rentang 940px) pada Baris 2 (3 kartu, lebar 280px, gap 50px), Baris 3 (2 kartu, lebar 445px, gap 50px), dan Baris 4 (1 kartu, lebar 940px). Toolbar interaktif (`+`, `−`, `↺`, dan `Layar Penuh`) dikembalikan dengan memanfaatkan browser native Fullscreen API (`wrapper.requestFullscreen()`) sehingga tampilan layar penuh terpusat di tengah layar secara responsif tanpa bug `<dialog>` atau scroll hijacking.
- **FlowPlayer (`src/styles/learning-flow.css`):** Subgrid kartu panel diatur memiliki proporsi seragam 2 kolom dengan `align-items: stretch` sehingga tinggi dan lebar kartu selalu seimbang.
- Verifikasi nyata: `bun run build` sukses 141 halaman, Pagefind search index 141 file; `bun test` 3 lulus.
- Commit message: `feat: align diagram grid symmetrically and restore native fullscreen toolbar`.

### Penyempurnaan Diagram Ekosistem & Tab Walkthrough Alur Kerja — 2026-11-19

- **BCEcosystemDiagram (`src/components/BCEcosystemDiagram.astro`):** Toolbar zoom/pan dan modal fullscreen dihapus untuk menghilangkan scroll hijacking dan glitch tampilan. Spacing antar-node dilebarkan (gap 80px), viewBox diperbesar ke 1020x640, label status (+Qty, -Qty, Jurnal, Pelunasan) digeser keluar jalur agar tidak bertabrakan dengan kartu modul.
- **FlowPlayer (`src/components/FlowPlayer.astro` & `src/styles/learning-flow.css`):** Kontrol player media (Putar, Sebelumnya, Berikutnya, Ulangi) dan bilah timer otomatis 8 detik dihapus. Diubah menjadi tab walkthrough interaktif: tombol pill nomor tahap dipertahankan, sedangkan konten panel diubah dari 3 kolom sempit menjadi tata letak bertingkat luas (Analogi & Konsep Bisnis di atas, diikuti subgrid 2 kolom untuk Dokumen BC dan Dampak Ledger).
- Verifikasi nyata: `bun run build` sukses 141 halaman, Pagefind search index 141 file; `bun test` 3 lulus.
- Commit message: `feat: convert FlowPlayer to clean tab walkthrough and expand diagram spacing`.

### Tambahan Halaman Ekosistem & Perbaikan UI — 2026-11-19

- Ditambahkan halaman `src/content/docs/00-orientasi/01-ekosistem-alur-kerja.mdx` yang memuat peta helikopter perputaran bisnis menyeluruh di BC (P2P, O2C, Inventory Costing, Cash Management, General Ledger, dan Integrasi API) dilengkapi simulasi `FlowPlayer` interaktif dan matriks dokumen operasional vs subledger.
- Ditambahkan komponen diagram visual responsif `src/components/BCEcosystemDiagram.astro` dengan fitur interaktif klik node SVG yang tersinkronisasi dua arah dengan `FlowPlayer`.
- Perbaikan UI: Ikon copy Expressive Code dipulihkan, komponen `CheatBox` dirapikan tanpa judul ganda, `FlowPlayer` dipercantik dengan badge nomor bulat, dan tabel Markdown diperbaiki (`th` non-sticky, `word-break: normal`, `white-space: nowrap` pada kolom dokumen) agar tidak memotong kata secara sempit.
- Verifikasi nyata: `bun run build` sukses 141 halaman, Pagefind search index 141 file; `bun test` 3 lulus.
- Commit message: `style: fix sticky table header, table word-break, and scale diagram typography`.

### Hasil U4 & U5 — 2026-11-19

- **U4 (Gaya Kartu & Tabs):** Ditambahkan aturan CSS di `src/styles/custom.css` untuk `.card-grid`, `.sl-link-card`, `.card`, dan `starlight-tabs` mengikuti token desain neutral v2.0 (border 1px `--bc-border`, radius `--bc-radius-md`, tanpa bayangan, hover border `--bc-accent`).
- **U5 (Restrukturisasi Landing Page):** Halaman `src/content/docs/index.mdx` disusun ulang mengikuti template `docs/DESIGN.md` Bagian 5: H1 + tujuan ringkas, 3 LinkCard seksi (*Belajar per Level*, *22 Cheatsheets*, *35 Latihan & Capstone*), panduan cara pakai, prasyarat sandbox CRONUS, dan komponen pelacak progres interaktif.
- Verifikasi nyata: `bun run build` sukses 140 halaman statis, Pagefind index selesai; `bun test` 3 lulus.
- Commit message: `feat: restructure landing into three sections and style cards`.

### Hasil U3 — 2026-11-19

- Dipasang dependensi font self-hosted `@fontsource-variable/geist` dan `@fontsource-variable/geist-mono` (v5.3.0) via bun, terkunci di `bun.lock`.
- `src/styles/custom.css` mengimpor font lokal dan memperbarui `--bc-font-sans` serta `--bc-font-mono` dengan fallback sistem lengkap.
- Verifikasi nyata: `bun run build` sukses 140 halaman; 11 berkas `.woff2` terbundel di `dist/_astro/`; 0 request ke CDN font eksternal (Google Fonts/Fontsource CDN bebas); `bun test` 3 lulus.
- Commit message: `style: self-host geist fonts`.

### Hasil Fase 5.9 — 2026-11-19

- Audit metadata: 139 file materi Markdown/MDX diverifikasi memuat `bc_version_verified: "29.x"` dan `last_verified: "2026-11-19"`; 15 catatan penanda `> ⚠️ Verifikasi:` terdata dengan penjelasan terperinci.
- Audit keamanan: 164 file kode/konten dipindai dengan pola regex rahasia (client secret, API key, token bearer, UUID tenant); 0 temuan data sensitif atau kredensial nyata.
- Audit navigasi: 140 halaman HTML hasil build diverifikasi Pagefind dan seluruh 23.366 tautan internal & anchor valid 100% tanpa error 404.
- Seluruh fase utama pembangunan situs (Fase 5.0 s.d. 5.9) resmi selesai.
- Commit message: `chore: content audit and link check`.

### Hasil Fase 5.8 — 2026-11-19

- Glosarium lengkap (`src/content/docs/glosarium.md`) selesai: tabel istilah Bahasa Indonesia ↔ English untuk Finance, Penjualan, Pembelian, Persediaan, RapidStart, dan Pengembang AL.
- Referensi resmi (`src/content/docs/referensi.md`) selesai: tautan ke dokumentasi Microsoft Learn, repositori GitHub (BCTech, AL-Go, ALAppExtensions), Study Guide MB-800/MB-820, dan roadmap AI at Work.
- Cheatsheet #12 Release & Upgrade Checklist (`src/content/docs/cheatsheets/12-release-upgrade-checklist.mdx`) selesai dan terdaftar pada indeks cheatsheet.
- Komponen `src/components/ProgressChecklist.astro` selesai: pelacak progres interaktif berbasis localStorage dengan touch target >= 44px, penghitung persentase/rasio selesai, dan terpasang pada halaman landing (`index.mdx`).
- Verifikasi nyata: `bun run build` sukses 140 halaman statis, Pagefind index selesai; `bun test` 3 lulus; audit 23.366 tautan internal/anchor valid tanpa tautan rusak.
- Commit message: `feat: glossary, references, progress tracker`.

### Hasil Fase 5.7b & 5.7c — 2026-11-19

- Ditambahkan seluruh modul AL-2 Intermediate (9 modul + indeks), AL-3 Advanced (8 modul + indeks), cheatsheet #19–#22, latihan AL4–AL9, dan Capstone AL (total 30 file baru).
- Sidebar di `astro.config.mjs` diperbarui memuat grup AL-2 Intermediate dan AL-3 Advanced.
- Indeks ketersediaan diperbarui di `04-al-developer/index.md`, `cheatsheets/index.md`, `latihan/al/index.md`, dan `index.mdx`.
- Verifikasi nyata: `bun run build` menghasilkan 139 halaman statis dengan Pagefind index; `bun test` 3 lulus; audit 23.033 tautan internal dan anchor berhasil 100% tanpa tautan rusak. Snippet AL berstatus Belum dikompilasi dengan fence teks.
- Commit message: `docs: add al developer path level 2, level 3, cheatsheets and capstone`.

### Draf Fase 5.7a — 2026-11-19

- Struktur AL Developer dan Latihan AL diterapkan setelah persetujuan diff DESIGN/sidebar. Placeholder .gitkeep dipindah dari 03-expert/developer-al ke 04-al-developer; tidak ada materi atau URL aktif lama yang dipindahkan. Grup AL-2/AL-3 belum ditambahkan.
- Lima belas halaman baru: indeks jalur, indeks AL-1, tujuh modul Fundamentals, indeks latihan AL, AL1–AL3 serta cheatsheet #17–#18. Materi berlabel Basic, memakai contoh MYP dan ID demo yang harus diperiksa konflik. Semua snippet AL ditampilkan sebagai text dan berstatus Belum dikompilasi. Tidak ada publish/operasi BC, komponen, CSS, font atau dependency baru.
- Verifikasi awal nyata: bun run build berhasil 109 halaman/Pagefind; bun test 3 lulus; audit struktur 7 modul/3 latihan dan 14.728 tautan internal/anchor lulus tanpa target hilang pada working tree yang menyertakan favicon lokal.
- Audit browser awal: 4 lulus, 1 gagal, 3 terinterupsi, 60 belum dijalankan. Tes mengharapkan details hint pada indeks /latihan/al/ yang tidak memiliki hint; error element(s) not found. Diusulkan kondisi hint hanya halaman latihan AL1–AL3; indeks tetap menjalani audit status/H1/Axe/overflow. Hasil cetak dan audit browser akhir belum tersedia. Preview berhenti (port 4323 tanpa listener).
- Fase 5.7a belum selesai/di-commit. Indeks lama disiapkan sebagai diff ketersediaan; belum diterapkan pada verifikasi di atas. Regresi lengkap, audit akhir dan cetak perlu dituntaskan. Kompilasi/symbols tenant, sandbox, Firefox/WebKit, screen reader dan macOS belum diuji. U3/AL-2/AL-3 belum dimulai; tidak ada push/deploy.
- Commit message rencana: `docs: add al developer path level 1 and cheatsheets`.


### Hasil Fase 5.7 — 2026-11-19

- Track 3B selesai sebagai materi situs: delapan modul dan indeks; cheatsheet #9 API/OData dan #10 AL; E4–E6; capstone Spreadsheet-to-BC. Indeks serta daftar 404 API diselaraskan. Kode contoh Python tersedia di examples/api; tidak ada perubahan komponen/CSS, font atau dependensi situs.
- Client memakai HTTPX 0.28.1, timeout melalui transport, validasi tujuan nextLink, paging, retry terbatas hanya untuk GET 429/503, ETag spesifik untuk PATCH, serta deep insert draft. Client tidak melakukan posting otomatis, tidak menyediakan importer CSV lengkap, webhook receiver, token cache atau journal produksi. Implementasi importer dan bukti sandbox merupakan tugas capstone pembelajar.
- Verifikasi nyata: bun run build berhasil (94 halaman/Pagefind); bun test 3 lulus; audit struktur 8 modul dan 4 latihan/capstone serta 11.316 tautan internal/anchor valid. Suite bunx playwright test --workers 4 --max-failures 1 lulus penuh 444 tes.
- Audit terarah content.ui.ts lulus 62 tes/6 dilewati: 15 halaman × desktop 1280px/mobile 360px × light/dark = 60 kondisi, ditambah 2 cetak. Status/H1, Axe WCAG 2A/AA + 2.1A/AA, overflow body, error JS, CheatBox dan hint keyboard diperiksa tanpa pelanggaran. PDF cheatsheet #9/#10 masing-masing satu halaman A4; render PNG diperiksa dan konten/sumber terlihat utuh.
- Tujuh tes Python dengan httpx.MockTransport lulus pada CPython 3.14.7: token form/error aman, paging, penolakan nextLink asing, retry GET 429 terbatas, timeout POST tanpa retry, PATCH/412, dan deep insert tanpa posting. Tidak ada token/kredensial nyata dibaca atau request tenant BC.
- uv run --with gagal rename cache dua kali (Access is denied), termasuk cache baru. Probe rename direktori biasa berhasil. Solusi teruji: uv venv pada .codex-tmp/api-tests-venv, uv pip install --python .../Scripts/python.exe --link-mode copy httpx==0.28.1, lalu uv run --no-project --python .../Scripts/python.exe python -m unittest discover -s examples/api -p "test_*.py" -v. Run yang diuji juga memakai --no-sync; uv memperingatkan opsi tersebut tidak berpengaruh bersama --no-project sehingga tidak diperlukan. Akar penyebab rename sementara belum dipastikan; tidak ada perubahan ACL, antivirus atau Python sistem. README mencatat alternatif ini.
- Koreksi audit 9 → 8 modul serta penambahan capstone diperiksa ulang. Karena highlighter AL tidak tersedia, dua snippet memakai text sesuai kurikulum tanpa library baru, tetap berstatus Belum dikompilasi. Warning build lama i18n kosong, fallback 404 dan sitemap tanpa site tetap ada.
- Artefak lokal: .codex-tmp/phase-5.7/ (verified-build.log, regression.log, content.log dan print/). Preview berhenti; port 4323 tanpa listener. Favicon lokal tetap di luar commit; audit aset tidak membuktikan checkout bersih tanpa favicon.
- Batas: tidak ada kompilasi/publish AL, posting/UAT BC, webhook sungguhan, atau impor CSV sandbox. Firefox/WebKit, screen reader, macOS dan Lighthouse tidak diuji ulang. U3 dan jalur AL-1–AL-3 belum dimulai. Tidak ada push/deploy.
- Commit message: `docs: add api track, cheatsheets and capstone`. Fase konten berikutnya 5.7a masih menunggu persetujuan rencana.


### Draf Fase 5.7 — 2026-11-19

- Ditambahkan delapan modul Track 3B dan indeks, cheatsheet #9–#10, E4–E6 dan capstone Spreadsheet-to-BC (15 halaman). Materi mencakup endpoint, OAuth/S2S, query/paging, invoice draft, ETag/retry/posting, custom API, webhook/automation dan client/capstone. Contoh Python dan tujuh tes mock berada di examples/api; client tidak menyediakan importer CSV lengkap atau posting otomatis.
- Sumber Microsoft diperiksa untuk S2S, invoice create/lines/update/post, custom API, webhook, query/paging, limit dan deprecation. Perubahan SOAP v29/OData v30 dibatasi pada Microsoft page yang diekspos sebagai web service. Snippet AL tetap Belum dikompilasi. Tidak ada request tenant, operasi Entra atau transaksi sandbox yang dijalankan.
- Build awal berhasil menghasilkan 94 halaman/Pagefind; bun test 3 lulus. Highlighter tidak mendukung al dan memakai txt; diusulkan fence text eksplisit tanpa dependensi. HTTPX 0.28.1 untuk tes Python terisolasi melalui uv belum berhasil disiapkan: httpcore 1.0.9 gagal rename cache dengan Access is denied (os error 5). Tujuh tes Python belum berjalan.
- Audit struktur awal berhenti karena salinan skrip masih mengharapkan 9 modul BA (8 !== 9); diusulkan ekspektasi 8 modul API, 3 latihan + 1 capstone. Audit browser dan cetak belum berjalan. Indeks/daftar 404 API disiapkan sebagai diff; regresi penuh menunggu penerapan.
- Fase 5.7 belum selesai/di-commit. Verifikasi Python, tautan, browser/Axe dan cetak harus dituntaskan. Firefox/WebKit, screen reader, macOS dan praktik BC belum diuji; U3 dan jalur AL-1–AL-3 tidak dimulai. Tidak ada push/deploy.
- Commit message yang direncanakan: `docs: add api track, cheatsheets and capstone`.


### Hasil Fase 5.6 — 2026-11-18

- Track Business Analysis selesai sebagai materi situs: sembilan modul, indeks track, cheatsheet #15–#16 dan E1–E3. Indeks Expert/latihan/cheatsheet dan keterangan ketersediaan di landing diselaraskan; ini bukan restruktur landing U5. Status AL mengikuti kurikulum terbaru tanpa memulai jalur AL.
- Studi kasus berisi BRD simulasi, process map/swimlane, sepuluh kebutuhan, FS-001 dan lima script UAT. Status fit tetap hipotesis, actual result belum diisi, UAT Belum dijalankan, R09/R10 terbuka dan sign-off Belum diminta. Selesainya materi tidak menyatakan gate praktik BC lulus.
- Verifikasi hasil akhir: bun run build berhasil (79 halaman dan Pagefind); bun test 3 lulus; audit struktur sembilan modul/tiga latihan dan 8.301 tautan internal/anchor lulus. bunx playwright test --workers 4 --max-failures 1 lulus penuh 388 tes tanpa pengecualian route BA.
- Audit terarah bunx playwright test content.ui.ts --config .codex-tmp/phase-5.6/playwright.config.ts: 62 lulus/6 dilewati, terdiri dari 15 halaman × desktop 1280px/mobile 360px × light/dark = 60 kondisi (status, H1, Axe WCAG 2A/AA + 2.1A/AA, overflow, error JS, CheatBox dan hint keyboard) serta 2 cetak PDF. Tidak ada pelanggaran Axe, overflow body atau error JavaScript pada kondisi tersebut. Kedua cheatsheet masing-masing 1 halaman A4.
- Percobaan audit dengan glob umum ikut mengumpulkan salinan tes draft lama dan gagal pada ekspektasi warna lama (272 lulus, 1 gagal, 2 terinterupsi, 503 belum dijalankan, 2 dilewati). Pemilihan diperjelas menjadi content.ui.ts tanpa mengubah ekspektasi; hasil ulang di atas lulus. Suite proyek sebenarnya sudah lulus penuh sebelumnya.
- Artefak lokal ada di .codex-tmp/phase-5.6/: final-build.log, final-regression.log, final-content-only.log, screenshot dan print/. Preview tes berhenti; port 4323 tidak memiliki listener. Favicon lokal masih belum dilacak dan tidak dimasukkan ke commit BA; audit aset mencakup working tree tersebut, bukan checkout bersih tanpa favicon.
- Batas: Firefox/WebKit, screen reader, macOS dan praktik sandbox/UAT belum diuji; Lighthouse tidak diulang pada fase ini. PDF diperiksa jumlah/ukuran halaman, tanpa inspeksi visual ulang hasil cetak terbaru. Warning i18n kosong, fallback 404 dan sitemap tanpa site tetap ada. Tidak ada komponen/CSS/dependensi baru, operasi tenant, push atau deploy; U3 dan jalur AL belum dimulai.
- Commit message: `docs: add business analysis track and exercises`. Tahap konten berikutnya adalah Fase 5.7, belum dimulai.


### Audit penutupan Fase 5.6 — 2026-11-18

- Pemeriksaan ulang mendapati sembilan modul BA, indeks track, cheatsheet #15–#16 dan E1–E3 tersedia lokal. Studi kasus memuat BRD simulasi, sepuluh kebutuhan, FS-001 dan lima script UAT; status praktik tetap Belum dijalankan, R09/R10 serta sign-off terbuka.
- Verifikasi nyata sebelum penerapan diff: build 79 halaman/Pagefind berhasil; bun test 3 lulus; audit struktur sembilan modul/tiga latihan dan 8.282 tautan internal/anchor lulus tanpa target hilang. Favicon lokal tersedia pada hasil build tetapi tetap di luar commit konten BA.
- Sumber resmi fit-to-standard/fit-gap, jenis pengujian/UAT dan study guide MB-800 diperiksa ulang. Study guide masih memuat skills measured 30 Juni 2026. Ini pemeriksaan dokumen, bukan eksekusi fitur BC atau bukti kelulusan latihan.
- Reproduksi terarah tes 404 Business Analysis pada desktop-light gagal: expected 404, received 200. Usulan menghapus hanya route yang sudah tersedia dari daftar 404; tes layout positif tetap mengikuti inventaris build. Indeks Expert/latihan/cheatsheet/landing diselaraskan dengan materi yang tersedia dan status AL pada kurikulum baru; tidak merestruktur landing U5.
- Fase 5.6 belum ditutup. Setelah diff disetujui, build/regression browser serta cetak kedua cheatsheet perlu diverifikasi terhadap hasil akhir. Audit browser/Axe/cetak lama tidak dianggap pengujian ulang saat ini. Firefox/WebKit, screen reader dan praktik BC sandbox belum diuji; U3/AL tidak dimulai.
- Commit message penutupan yang direncanakan: `docs: add business analysis track and exercises`.


### Hasil U2 — 2026-11-18

- src/styles/custom.css memakai warna netral light/dark DESIGN.md 3.1 dengan aksen teal/status tetap, radius md 8px/sm 6px, heading 600, tracking H1–H2 -0.02em/H3 -0.01em dan isi 0. Stack font tetap. Geist/U3, bobot label/sidebar 500, komponen/U4 serta landing/U5 belum dikerjakan. Tidak ada dependensi, markup, materi atau CSS lain yang diubah dalam U2.
- Nama variabel diverifikasi pada Starlight 0.43.1: gray-7 → surface-2; bg-nav/backdrop-overlay → bg; blue/orange/green/red/purple-low → surface, base/high → info/warning/success/danger/expert. Sebanyak 24 variabel warna Expressive Code dipetakan untuk latar, border, gutter, tab editor, terminal, tombol copy/tooltip dan selection; daftar lokal .codex-tmp/phase-U2/additional-mappings.json. Header solid, border bawah 1px, tanpa blur/bayangan; sidebar aktif/hover surface-2, group-label muted.
- Verifikasi nyata: bun run build berhasil (79 halaman dan Pagefind); bun test 3 lulus. Suite proyek bunx playwright test --workers 1 --max-failures 1: 79 lulus, 1 gagal, 300 belum dijalankan. Error e2e/layout.ui.ts:24 mengharapkan /03-expert/business-analysis/ berstatus 404 tetapi mendapat 200 karena materi Fase 5.6 sudah ada di working tree. Ekspektasi tersebut tidak diubah dalam U2.
- Audit tambahan U2: 347 lulus, 21 skip (cetakan hanya desktop-light); 84 URL termasuk /404.html dan lima URL tidak tersedia × 1280px/360px × light/dark = 336 keadaan; Axe WCAG 2 A/AA dan 2.1 A/AA menemukan 0 pelanggaran. Status/H1 sesuai; 0 overflow, error JavaScript atau request font eksternal. Header/sidebar, skip-link, Ctrl+K, hasil search dan Escape diuji pada empat kondisi.
- Kontras muted/link pada bg/surface, label badge, body/judul note/caution/danger dan kode inline memenuhi 4.5:1; minimum 4.81:1. Border netral terhadap bg di bawah 3:1: light #e4e4e7/#ffffff = 1.27:1, dark #262626/#0a0a0a = 1.31:1. Ini pemisah dekoratif; palet tidak diubah. Pasangan rinci di .codex-tmp/phase-U2/contrast.json.
- Tujuh cheatsheet 01–07 dicetak menjadi PDF: masing-masing 1 halaman A4 (594.96 × 841.92 pt); tujuh render PNG diperiksa. Lighthouse mobile landing satu pengukuran lokal: Performance 100, Accessibility 100. Percobaan awal gagal ENOENT lighthouse-profile/chrome.pid karena direktori profil belum dibuat. Setelah direktori dibuat, percobaan di sandbox macet sebelum audit karena HTTP lokal tidak mendapat respons. Probe terisolasi gagal dalam 12 detik di sandbox, sedangkan probe yang sama di luar sandbox menerima HTTP 200 dalam 2137ms. Lighthouse di luar sandbox kemudian lulus 1 tes dalam 10.9 detik tanpa mengubah situs.
- Capture sebelum/sesudah: 20/20 PNG untuk landing, modul RapidStart, cheatsheet navigasi, Orientasi dengan aside dan 404 pada empat kondisi; 4 tes capture sesudah lulus. Artefak, PDF dan laporan lokal berada di .codex-tmp/phase-U2/ dan diabaikan Git.
- Satu-satunya perubahan ekspektasi tes: e2e/layout.ui.ts:56, surface dark rgb(21, 31, 43) → rgb(17, 17, 17), light rgb(246, 248, 250) → rgb(250, 250, 250), mengikuti token surface baru. Grep src/components untuk hex/px/font-family langsung: 0 temuan. git diff --check lulus.
- Batas: Brave/Chromium Windows; Firefox/WebKit, screen reader, macOS dan praktik BC sandbox belum diuji. Suite proyek belum lulus penuh karena ekspektasi 404 lama; Lighthouse hanya landing/satu pengukuran lokal. Server dan browser tes dikelola runner. Pekerjaan Fase 5.6/favicon yang sudah ada tidak dimasukkan ke commit U2. Tidak ada push/deploy. Usulan layout lanjutan sudah disetujui terpisah untuk setelah penutupan U2; belum diterapkan pada hasil verifikasi ini. U3 belum dimulai.
- Commit message: style: apply neutral color tokens and heading rhythm.

### Hasil U1 — 2026-11-18

- DESIGN.md v2.0 yang disediakan pengguna dipertahankan apa adanya, tanpa mengedit isi. SHA-256: 5ebb98922ff23c284109d59e4d8f2e60883e14e4d919cf57f3132bec4ddb248b. Perbandingan memakai DESIGN.md 1.x dari HEAD sebelum commit U1.
- Bagian 4.10 Search adapter dan 4.11 FlowPlayer/ReferenceVideo identik setelah normalisasi format Markdown. Implementasi cetak satu kolom A4, margin 12mm, token cetak, URL sumber serta aturan pemutusan dipertahankan. Kalimat mode cetak umum lama “2 kolom bila perlu” dihapus pada v2.0; ini dilaporkan sebagai selisih tanpa mengubah sumber v2.0. Checklist lama tetap tercakup; v2.0 memperluas pemeriksaan font/fallback, kontras sintaks dan build/Bun/Playwright.
- Verifikasi dokumen dan baseline nyata: build 79 halaman berhasil; empat tes capture lulus dan menghasilkan 20 screenshot sebelum perubahan (lima jenis halaman × desktop/mobile × light/dark). Grep src/components untuk hex/px/font-family langsung menemukan 0 hasil. Artefak di .codex-tmp/phase-U2/. Verifikasi penuh perubahan visual dijalankan pada U2.
- U1 hanya dokumen; tidak mengubah CSS, font, markup, komponen atau materi. Ada pekerjaan Fase 5.6/favicon yang belum di-commit sebelum U1 dan tidak dimasukkan ke commit U1. Tidak ada push/deploy. Firefox/WebKit, screen reader dan macOS belum diuji.
- Commit message: docs: update design system to v2.0 (neutral, nextjs-docs-inspired).


### Hasil Fase 5.5 — 2026-11-18

- Modul Intermediate 2.1–2.16, latihan M1–M10 dan cheatsheet #14 Configuration Worksheet / RapidStart tersedia. Seluruh halaman memuat metadata serta sumber Microsoft; modul memakai tujuh bagian dan CheatBox enam baris, latihan memakai kriteria daftar biasa dan hint tertutup. Modul 2.17 dan Intercompany tetap opsional/ditunda.
- Verifikasi dokumen membedakan User Groups legacy dari Security Groups, permission efektif dari profile/license, serta VAT simulasi dari aturan pajak Indonesia. Availability agents diperiksa menurut region/bahasa/tenant; tidak ada aktivasi AI atau billing. Import, Validate dan Apply RapidStart dibedakan; package kecil tidak dianggap konfigurasi penuh company.
- Sebelum penerapan diff indeks: build 64 halaman/Pagefind berhasil; bun test lulus; audit struktur 16 modul dan 10 latihan lulus. Audit seluruh HTML menemukan 5589 tautan internal/anchor valid dan hanya temuan aset /favicon.svg pada 64 halaman. Favicon tetap ditunda sesuai arahan pengguna, sehingga audit aset keseluruhan tidak dinyatakan bersih.
- Audit browser 108 kombinasi halaman baru pada desktop 1280px/mobile 360px dan light/dark lulus: status 200, satu H1, axe, overflow body, error JavaScript, CheatBox, serta hint lewat keyboard. Satu pemeriksaan cetak lulus: PDF cheatsheet satu halaman A4; tiga pemeriksaan cetak di proyek lain sengaja dilewati. Artefak lokal di .codex-tmp/phase-5.5/.
- Preview tes dihentikan otomatis. Tidak ada perubahan komponen/CSS/dependensi, operasi tenant, praktik sandbox, transfer bank, email nyata, push atau deploy. Warning i18n kosong, fallback 404 dan sitemap tanpa site tetap ada; build berhasil. Firefox/WebKit, screen reader dan gate praktik BC belum diuji.
- Commit message: docs: add level 2 intermediate, rapidstart cheatsheet and exercises. Fase 5.6 belum dimulai.


### Hasil Fase 5.4 — 2026-11-18

- Delapan modul 1.1–1.8 dan latihan B1–B8 tersedia dalam bahasa Indonesia dengan metadata dan sumber Microsoft. Modul memuat tujuh bagian wajib serta CheatBox enam baris; latihan memuat tujuan, prasyarat, langkah, empat kriteria lulus, estimasi dan hint tertutup. Modul Sales menautkan pilot interaktif yang sudah ada.
- Verifikasi sebelum penerapan diff indeks: build berhasil menghasilkan 37 halaman dan indeks Pagefind; 3 tes Bun lulus; struktur/metadata 16 halaman lulus. Audit menemukan 2.100 tautan internal/anchor valid serta /favicon.svg hilang yang direferensikan 37 halaman. Favicon tidak diperbaiki sesuai arahan pengguna; audit tautan keseluruhan tidak dinyatakan bersih.
- Pengujian pertama menemukan axe label pada checkbox Markdown. Setelah persetujuan, 32 kriteria lulus B1–B8 diubah menjadi daftar biasa. Build, tes Bun dan audit struktur diulang. Percobaan suite gabungan berikutnya dihentikan karena selector hint tes sementara ikut memilih sidebar; selector dibatasi ke konten setelah persetujuan. Hasil suite gabungan itu tidak dinyatakan seluruhnya lulus.
- Pengujian terfokus terakhir: 64 audit halaman baru lulus pada desktop 1280px/mobile 360px, light/dark; mencakup axe, overflow body, error JavaScript, CheatBox serta hint lewat keyboard. Pemeriksaan regression route/404, navigasi, search dan pilot telah dijalankan pada percobaan gabungan sebelumnya; tidak diulang setelah perubahan selector tes sementara yang tidak memengaruhi source situs.
- Screenshot modul master data dan latihan B4 disimpan lokal di .codex-tmp/phase-5.4/. Preview otomatis dihentikan. Tidak ada komponen/CSS/dependensi baru atau eksekusi transaksi sandbox. Tracker tersimpan tetap Fase 5.8.
- Warning lama i18n kosong, fallback 404 dan sitemap tanpa site masih ada; build berhasil. Firefox/WebKit, screen reader, playback video eksternal dan praktik BC belum diuji. Tidak ada push atau deploy.
- Commit message: docs: add level 1 basic and exercises. Fase 5.5 belum dimulai.


### Pilot alur Sales interaktif — 2026-11-18

- Halaman `/01-basic/alur-sales/` tersedia lewat sidebar Basic: analogi toko CRONUS, enam tahap Quote → Order → Shipment → Invoice → Payment → Apply, dokumen dan dampak utama per tahap. Ini pilot tambahan yang diminta pengguna; Fase 5.4 belum ditandai selesai.
- FlowPlayer mendukung Putar/Jeda (delapan detik per tahap), navigasi manual, Ulangi, berhenti di akhir, serta jeda saat tab tersembunyi. Penanda bernomor dan status teks melengkapi warna. Reduced motion menyembunyikan gerak progress; semua penjelasan tersedia tanpa JavaScript dan saat cetak.
- ReferenceVideo memuat video setup customer resmi Microsoft Learn hanya setelah klik, tanpa autoplay; tautan sumber selalu tersedia. Video adalah materi prasyarat, bukan demo seluruh alur atau bukti tampilan BC 29.x. Pengujian wrapper memakai respons tiruan; playback layanan eksternal belum diverifikasi. Alat browsing sebelumnya tidak dapat membuka redirect player Microsoft.
- DESIGN.md mencatat pengecualian animasi pembelajaran dan embed, kontrol, token serta fallback. Implementasi Astro/custom element dan stylesheet terpisah; tidak ada dependensi baru.
- Verifikasi nyata: build dua kali berhasil (21 halaman dan indeks Pagefind); `bun test` 3 lulus; suite Playwright lengkap 148 lulus. Setelah perapian panah dan jarak tombol, build dan 20 tes pilot diulang, seluruhnya lulus pada desktop/mobile 360px dan light/dark. Axe tidak menemukan pelanggaran pada halaman pilot; keyboard Enter, pause/resume, reset, akhir, reduced motion, tab tersembunyi, tanpa JS dan lazy video wrapper diuji. Screenshot desktop/mobile terbaru diinspeksi; tidak ada overflow body. `git diff --check` lulus.
- Preview otomatis dihentikan; pemeriksaan port 4323 tidak menemukan listener. Tidak ada akses tenant/transaksi sandbox, push atau deploy. Firefox/WebKit, screen reader dan playback video sungguhan belum diuji. Warning lama i18n kosong, fallback 404 dan sitemap tanpa site masih ada; build berhasil.
- Commit message: `feat: add interactive sales flow and reference video`.

| Tanggal | Fase | Commit message | Catatan |
|---|---|---|---|
| 2026-11-18 | 5.0 | `chore: init starlight site and content structure` | Astro Starlight diinisialisasi dengan bun; struktur Bagian 2 tersedia; `bun run build` berhasil (4 halaman dan indeks Pagefind). |
| 2026-11-18 | 5.1 | `fix: finish phase 5.1 checks and cheatsheet link` | Design tokens, landing, sidebar, dan komponen inti selesai; build, tes komponen/metadata, dan audit tautan lulus; Lighthouse mobile landing Performance 100, Accessibility 100. |
| 2026-11-18 | 5.2 | `docs: add level 0 orientation` | Materi Orientasi dan latihan O0/gate Level 0; build berhasil, 333 tautan internal/anchor valid, template dan komponen hasil render diperiksa. |
| 2026-11-18 | 5.3 | `docs: add core cheatsheets (nav, flow, ledger, posting, errors)` | Tujuh cheatsheet, CSS cetak A4, 613 tautan valid, mobile/copy dan hasil cetak diperiksa. |

### Hasil Fase 5.0

- Dependensi: Astro `7.4.12`, Starlight `0.43.1`, Sharp `0.35.5`; versi terkunci di `bun.lock`.
- Semua direktori Bagian 2 tersedia, termasuk track opsional sebagai folder kosong dengan `.gitkeep`.
- `index.mdx`, `glosarium.md`, dan `referensi.md` berisi kerangka Markdown dengan metadata wajib. Metadata versi mengikuti target kurikulum; materi BC belum diverifikasi di sandbox.
- Schema konten mewajibkan `bc_version_verified` dan `last_verified`.
- Tampilan bawaan Starlight digunakan; tidak ada komponen custom. `docs/DESIGN.md` yang sudah ada dipertahankan.
- Verifikasi nyata: `bun run build` exit code 0; menghasilkan 4 halaman statis dan indeks pencarian Pagefind.
- Warning build: koleksi `i18n` kosong, entry `docs → 404` tidak ditemukan (fallback 404 tetap dihasilkan), dan sitemap dilewati karena opsi `site` belum ditentukan.
- Interaksi search, dark mode, dan tampilan mobile belum diuji di browser. Tidak ada server yang dijalankan atau deploy; cakupan permintaan Fase 5.0 ini lokal.
- Setup awal dan implementasi UI tercakup dalam checkpoint `08246e0` (`chore: checkpoint handbook setup and phase 5.1 work`).

### Hasil Fase 5.1

- Design tokens, landing, sidebar, VersionBadge, LevelBadge, CheatBox, dan halaman indeks sudah dibuat; format sidebar disesuaikan dengan Starlight 0.43.1.
- Tes nyata: bun test lulus 3 tes; bun run build berhasil dengan 13 halaman dan indeks Pagefind.
- Browser: search sandbox menghasilkan 2 hasil; tema terang/gelap berganti; landing pada viewport 360px tidak overflow horizontal (scrollWidth 345px).
- Anchor navigasi diperbaiki menjadi `/cheatsheets/#navigasi--shortcut`; audit 274 tautan internal/anchor di 13 halaman lulus.
- Tes fixture sementara melalui build nyata: CheatBox, LevelBadge Expert, dan VersionBadge usang berhasil dirender; halaman tanpa `bc_version_verified` dan `last_verified` ditolak build sesuai harapan. Fixture dihapus dan build final kembali berhasil.
- Audit source: tidak ada hex/px/font-family langsung dalam komponen; LevelBadge Basic ditemukan dalam HTML hasil build.
- Lighthouse mobile pada landing lokal: Performance 100 dan Accessibility 100. Laporan lokal: `.codex-tmp/lighthouse-phase-5.1.report.html` dan `.json` (tidak masuk Git).
- Warning build i18n kosong, fallback 404, dan sitemap tanpa `site` masih ada; build berhasil.
- Preview lokal sudah dihentikan. Audit keyboard manual lengkap dan print preview belum dilakukan. Belum ada cheatsheet berisi materi; print diuji setelah kontennya tersedia. Skor Lighthouse terbatas pada landing dan satu pengukuran lokal, bukan jaminan semua halaman.
- Fase 5.2 dilanjutkan atas persetujuan pengguna. Tidak ada deploy atau push.

### Hasil Fase 5.2

- Materi Orientasi mencakup pengenalan BC, online/on-premises, tenant/environment/company, sandbox, navigasi, siklus rilis, dan lokalisasi Indonesia; penjelasan ditulis ulang dengan rujukan resmi Microsoft.
- Halaman menjadi `src/content/docs/00-orientasi/index.mdx` agar memakai CheatBox; URL `/00-orientasi/` tetap sama. Status ketersediaan Orientasi di landing diperbarui.
- Template materi tujuh bagian, metadata wajib, satu H1, satu CheatBox tujuh baris, latihan O0, hint, dan gate Level 0 tersedia.
- Verifikasi nyata: `bun run build` berhasil menghasilkan 13 halaman dan indeks Pagefind; audit 333 tautan internal/anchor lulus; pemeriksaan urutan template, metadata, H1, CheatBox, serta latihan/hint pada hasil render lulus; `git diff --check` lulus.
- Verifikasi dokumentasi dibedakan dari praktik sandbox. Belum ada interaksi dengan tenant atau data nyata; gate harus dijalankan sendiri oleh pembelajar. Pemeriksaan browser/Lighthouse untuk halaman Orientasi belum dilakukan ulang.
- Warning i18n kosong, fallback 404, dan sitemap tanpa `site` masih ada; build berhasil. Tidak ada dependensi baru, server yang dijalankan, deploy, atau push pada fase ini.
- Fase 5.3 dilanjutkan atas persetujuan pengguna.

### Hasil Fase 5.3

- Tujuh cheatsheet utama tersedia: navigasi/shortcut, alur dokumen, ledger entries map, posting groups, troubleshooting error, setup checklist, dan pre-posting checklist. Semua memuat metadata serta sumber resmi Microsoft; contoh memakai sandbox CRONUS.
- Indeks dan tautan landing diperbarui. CSS cetak khusus cheatsheet mengikuti docs/DESIGN.md, termasuk A4, margin 12mm, URL sumber tercetak, dan navigasi/footer disembunyikan.
- Verifikasi nyata: bun run build berhasil menghasilkan 20 halaman dan indeks Pagefind; audit 613 tautan internal/anchor lulus; tujuh halaman memiliki metadata serta sumber resmi; git diff --check lulus.
- Browser: ketujuh halaman lulus pemeriksaan overflow body pada viewport 360px. Tema gelap/terang diperiksa; tombol copy menyalin tiga shortcut yang sesuai ke clipboard.
- Cetak nyata melalui Playwright dan profil Brave terpisah: ketujuh PDF masing-masing 1 halaman A4 (594.96 x 841.92 pt), dirender untuk inspeksi visual. Konten dan URL sumber terlihat utuh. Perbaikan kolom pertama memastikan angka 10 tetap satu baris; pemeriksaan DOM mobile dan mode cetak lulus, serta render terbaru pre-posting checklist diperiksa.
- Artefak verifikasi lokal berada di .codex-tmp/phase-5.3/verified-print/ dan tidak masuk Git. Percobaan CLI cetak sebelumnya macet; verifikasi akhirnya berhasil melalui Playwright.
- Tidak ada dependensi proyek baru. Alat tes sementara dan hasil cetak tidak dilacak Git. Browser tes serta server preview dihentikan setelah pemeriksaan.
- Batas: transaksi sandbox belum dijalankan; Lighthouse tidak diulang untuk ketujuh cheatsheet. Warning i18n kosong, fallback 404, dan sitemap tanpa site masih ada; build berhasil. Tidak ada deploy atau push.
- Fase 5.4 menunggu persetujuan.

### Perbaikan layout dan TOC akhir halaman — 2026-11-18

- Atas persetujuan pengguna, layout desktop memakai container 1440px, sidebar/TOC 288px, header sejajar, scrollbar sidebar disembunyikan tanpa mematikan scrolling, tabel cheatsheet memakai ruang tersedia, dan TOC memakai garis penanda vertikal. Batas baca modul desktop ber-TOC menjadi 88ch; stack font tidak berubah dan U3 tidak dimulai.
- Opsi B yang disetujui diterapkan: pada General Ledger 1920px, artikel 621 → 759px, gap artikel–TOC 219 → 81px, jarak sebelum pagination 96 → 24px dengan menyembunyikan metadata footer kosong. DESIGN.md mencatat keputusan dan pengecualian ini.
- Diagnosis menemukan 61/67 route ber-TOC tidak memilih bagian terakhir pada dasar halaman. Adapter src/scripts/toc-bottom.js diimpor melalui Footer.astro, menyelaraskan TOC desktop/mobile hanya pada dasar halaman; observer native tetap menangani posisi lain. Adapter memakai setter protected Starlight 0.43.1, bukan API publik stabil, sehingga wajib diuji ulang saat upgrade.
- Verifikasi hasil build nyata tanpa injeksi prototipe: bun run build berhasil menghasilkan 79 halaman dan indeks Pagefind; bun test 3 lulus; tes TOC 12 lulus/6 dilewati, meliputi 67 route × 6 kondisi (1920/1280/360px, light/dark) = 402 keadaan tanpa overflow, serta kembali ke awal pada desktop/mobile.
- Audit browser 347 lulus/21 dilewati: 84 URL × 4 kondisi = 336 keadaan, 0 pelanggaran Axe WCAG 2A/AA + 2.1A/AA, 0 overflow body, 0 error JavaScript. Tujuh cheatsheet 01–07 masing-masing tetap satu halaman A4. Tes interaksi terpilih 60 lulus. Lighthouse mobile landing Performance 97, Accessibility 100.
- Suite Playwright penuh tanpa filter belum lulus: ekspektasi lama 404 untuk /03-expert/business-analysis/ sudah tidak cocok dengan materi lokal yang tersedia, sehingga kasus tersebut dikecualikan dari tes interaksi; audit tetap memeriksa route aktual. Proses browser pertama terputus dengan exit code 4; pengulangan selesai dengan exit code 0. Warning build lama i18n, fallback 404 dan sitemap tanpa site tetap ada.
- Artefak dan screenshot hasil build: .codex-tmp/toc-bottom-verified/ (tidak masuk Git). Firefox/WebKit, screen reader, macOS, resize dan audit keyboard TOC khusus belum diuji. Tidak ada dependensi baru, push, deploy, atau perubahan materi; pekerjaan Fase 5.6/favicon yang sudah ada tidak dimasukkan ke perubahan ini.
- Commit message usulan: `fix: align documentation layout and final toc section`.

### Perbaikan urutan latihan — 2026-11-18

- Grup latihan di astro.config.mjs diurutkan eksplisit Basic → Intermediate → Expert; daftar halaman tiap grup tetap autogenerated. Sebelumnya bobot grup sama sehingga urutan alfabetis menempatkan Expert sebelum Intermediate dan pagination B8 ikut meloncat ke Expert.
- B8 sekarang menuju indeks Latihan Intermediate, lalu M1; M10 menuju indeks Latihan Expert. Navigasi kembali pada kedua batas level diperiksa. Urutan M1–M10 tetap numerik; URL dan konten materi tidak berubah.
- Konfigurasi awal gagal build karena format label bersama autogenerate tidak didukung sejak Starlight 0.39.0. Setelah diff koreksi disetujui, autogenerate dibungkus dalam items sesuai versi terpasang.
- Verifikasi nyata: bun run build berhasil menghasilkan 79 halaman dan indeks Pagefind; bun test 3 lulus; bunx playwright test e2e/exercise-order.ui.ts --max-failures 1 menghasilkan 12 lulus pada desktop 1280px/mobile 360px dan light/dark. Tes regresi mencakup urutan sidebar serta klik pagination maju/mundur antarlevel. git diff --check lulus; preview tes dihentikan.
- Batas: suite Playwright lengkap, Axe, cetak, Lighthouse, Firefox/WebKit, screen reader dan macOS tidak diulang untuk perubahan urutan ini. Warning build lama i18n, fallback 404 dan sitemap tanpa site tetap ada. Tidak ada dependensi baru, push/deploy, atau pekerjaan U3.
- Commit message usulan: `fix: order exercises by learning level`.

### Perbaikan pembagian kolom cheatsheet — 2026-11-19

- Aturan desktop yang memaksa sel terakhir width 100% dihapus. Tabel cheatsheet memakai display table/table-layout auto, lebar 100%, serta pemenggalan kata normal; kolom mendapat ruang menurut isi. DESIGN.md 4.8 diselaraskan. Mobile dan cetak memakai aturan sebelumnya.
- Diagnosis pada 1920px: Gap-Fit sebelumnya memberi Effort 800px dari 1056px; prototipe memberi Kebutuhan 35 → 199px dan Catatan/solusi 34 → 247px. Pre-posting Pemeriksaan 36 → 187px; Posting Groups Input 84 → 303px. Penyebab berasal dari aturan CSS yang terlalu umum pada kolom terakhir.
- Verifikasi nyata setelah penerapan: build 94 halaman/Pagefind dan bun test 3 lulus. Audit terarah 12 cheatsheet × 1920/1280/360px × light/dark = 72 tes lulus; tidak ada overflow body atau pelanggaran Axe WCAG 2A/AA + 2.1A/AA. Semua kata alfabetis pada sel desktop diperiksa agar tidak terpecah antarbaris. Dua belas PDF masing-masing satu halaman A4; jumlah/ukuran halaman diuji, inspeksi visual seluruh PDF belum diulang. Screenshot pre-posting 1920px diperiksa dan pembagian kolom terbaca.
- Artefak lokal .codex-tmp/table-review/ mencakup tests.log, screenshot dan print/. git diff --check lulus; preview port 4323 berhenti. Suite Playwright penuh, Firefox/WebKit, screen reader, macOS dan Lighthouse tidak diulang. Tidak ada materi, dependency, U3, push/deploy atau perubahan favicon.
- Commit message: `fix: balance cheatsheet table columns`.

### Pelebaran teks cheatsheet desktop — 2026-11-19

- Batas 72ch pada paragraf/list/blockquote langsung dalam bc-cheatsheet dilepas untuk desktop mulai 72rem. Teks kini memakai lebar konten yang sama dengan tabel; DESIGN.md 3.3/3.5/4.8 diselaraskan. Aturan mobile dan cetak tetap.
- Verifikasi nyata: build 94 halaman/Pagefind dan 3 tes Bun lulus. Dua belas cheatsheet × 1920/1280/360px × light/dark = 72 tes browser lulus; lebar paragraf/list/blockquote desktop sesuai lebar parent dalam toleransi 1px. Pemeriksaan pemenggalan kata tabel, overflow body dan Axe WCAG 2A/AA + 2.1A/AA lulus. Dua belas PDF masing-masing tetap satu halaman A4. Screenshot Setup Checklist 1920px dark diperiksa; teks memakai lebar tersedia.
- Artefak lokal di .codex-tmp/cheatsheet-text/. Preview port 4323 berhenti; git diff --check lulus. Suite Playwright penuh, Lighthouse, Firefox/WebKit, screen reader dan macOS tidak diulang; PDF hanya diverifikasi jumlah/ukuran halaman, tanpa inspeksi visual seluruh PDF. Tidak ada materi/dependensi baru, push/deploy atau perubahan favicon; AL-1 belum dimulai.
- Commit message: `style: expand cheatsheet text to available width`.


### Contoh praktik, simulasi, dan video modul — 2026-11-19

- Menambahkan Contoh praktik di 68 modul Orientasi, Basic, Intermediate, Expert dan AL Developer. Masing-masing memuat kondisi awal, langkah, dan hasil yang diharapkan dengan skenario demo.
- Menambahkan 9 simulasi untuk General Ledger, Purchasing, Inventory, Approval, Bank, RapidStart, UAT, Invoice Draft API, dan Debug AL. Total 11 termasuk Ekosistem dan Sales. Simulasi linear memakai penanda arah dan kontrol Putar/Jeda, Sebelumnya/Berikutnya, pilih tahap, serta Ulangi.
- Bagian Tonton demo tersedia di 12 halaman. Sepuluh halaman memakai 12 embed dari 7 video Microsoft Learn, dan dua halaman memakai tautan koleksi resmi. Cakupan klip dijelaskan di tempat. Tidak ada dependensi baru.
- Verifikasi nyata lewat bun run build (141 halaman, Pagefind), bun test (3 lulus), serta Playwright Chromium/Brave pada 1280 dan 360 px di tema terang dan gelap. Dari 388 kasus terarah, 386 lulus pada putaran awal. Dua kasus desktop Ekosistem memilih kontrol mobile yang tersembunyi. Setelah selector memakai node SVG di desktop, keempat kasus Ekosistem lulus pada pengujian ulang. Tes Sales mencakup Axe, reduced motion, mode tanpa JS, dan kontrol pemutaran. git diff --check lulus.
- Batas pengujian mencakup pemutaran eksternal (embed diuji dengan respons simulasi), eksekusi langkah di sandbox BC, Firefox/WebKit, screen reader, macOS, dan suite Playwright penuh.
- Commit message: `feat: add hands-on examples and demos across BC modules`.


### Cheat box tiga kelompok di semua modul — 2026-11-19

- Pola dari Ekosistem diterapkan ke 67 modul lain, termasuk Alur Sales interaktif. Tiga label mengikuti topik modul. Poin ringkasan yang sudah ada dipertahankan, dengan urutan Sales disesuaikan menurut tahap.
- CheatBox dan CheatGroup berbagi markup serta aturan layout di DESIGN.md 4.3. Kotak memakai tiga kolom saat ruang cukup dan satu kolom saat sempit.
- Build 141 halaman dan 3 tes Bun lulus. Hasil render seluruh 68 modul memuat tepat satu Cheat box dan tiga kelompok. Playwright Brave lulus 28 tes terarah pada 7 halaman dengan viewport 1280/360 px serta tema terang/gelap. Layout, overflow dalam kotak, dan Axe pada kotak lulus. Screenshot Sales desktop gelap dan mobile terang diperiksa.
- Suite Playwright penuh, Firefox/WebKit, screen reader, macOS, dan cetak tidak diuji ulang. Preview dihentikan dan git diff --check lulus.
- Commit message: `style: roll out grouped cheat boxes across modules`.


### Sorotan kata kunci Cheat box — 2026-11-19

- Istilah kunci di 67 modul diberi penekanan tebal. Ekosistem sudah memakai pola ini. Pintasan keyboard di Orientasi dan Navigasi memakai elemen kbd dengan token yang ada. Isi ringkasan dipertahankan.
- Build 141 halaman dan 3 tes Bun lulus. Struktur 68 Cheat box diperiksa pada hasil render. Playwright Brave lulus 32 tes layout dan Axe terarah untuk 8 halaman × desktop/mobile × tema terang/gelap. Di Navigasi, tiga pintasan dan lima istilah diperiksa secara eksplisit.
- Firefox/WebKit dan cetak belum diuji ulang. Preview dihentikan dan git diff --check lulus.


### RapidStart di lapangan: 5 kategori kendala, pre-check, dan M11 — 2026-12-11

- Menambahkan modul **2.8b RapidStart di lapangan** (`02-intermediate/08b-rapidstart-kendala-lapangan.mdx`, sidebar order 8.5) berisi lima kategori kendala migrasi master data dari pengalaman penulis: salah mapping/kelengkapan dimensi, tipe & template item, format/panjang data, Fixed Asset & Depreciation Book, serta relasi/urutan upload. Tiap kategori memuat gejala, penyebab, dan pencegahan. Semua kode klien diganti dengan contoh fiktif. Fakta BC diverifikasi ke Microsoft Learn (apply/set up configuration packages, item types, item charges, dimensions). Satu butir ditandai `⚠️ Verifikasi` (kapan Type item masih bisa diubah setelah ada entry).
- Menambahkan **Cheatsheet #24 Pre-Upload Data Checklist** (12 butir, satu halaman A4) dan latihan **M11 — Pre-check data master RapidStart**. Sidebar, indeks cheatsheet (23 cheatsheet), indeks latihan Intermediate (11 latihan), tautan di 2.8 dan #14, serta ProgressChecklist (0/37, Level 2 0/11) diperbarui. Tes `e2e/exercise-order.ui.ts` disesuaikan: M11 kini latihan terakhir Intermediate sebelum Expert.
- Menambahkan `examples/rapidstart/`: `precheck.py` (stdlib Python 3.10+, tanpa koneksi BC), `rules.json`, data fiktif dengan 17 ERROR + 1 WARNING + 2 INFO yang sengaja ditanam di kelima kategori (termasuk CSV berpemisah `;`), README, dan 12 tes `unittest`. `.gitignore` ditambah `__pycache__/`.
- Verifikasi nyata: `uv run --no-project python -m unittest discover -s examples/rapidstart` 12 lulus (Python 3.10.12 dan 3.13); `bun run build` 163 halaman + Pagefind (warning lama i18n/404/sitemap tetap); `bun test` 3 lulus; 0 tautan internal rusak pada 7 halaman baru/berubah; Playwright Chromium headless 32 lulus (exercise-order 3 tes + Axe WCAG 2A/AA + 2.1A/AA, overflow body, dan error JS pada 5 route × 1280/360 px × light/dark). PDF A4 cheatsheet #24 = 1 halaman (#14 tetap 1 halaman) dan diperiksa visual.
- Batas: build dan Playwright dijalankan di salinan Linux (bukan Windows lokal), dengan `chromiumSandbox: false` lewat config sementara; suite Playwright penuh, Lighthouse, Firefox/WebKit dan screen reader tidak diulang. Langkah sandbox BC di M11 (langkah 6) belum dieksekusi. `max_len` di `rules.json` adalah titik awal yang perlu dicocokkan dengan sandbox. Artefak build: `.codex-tmp/rapidstart-phase/` (diabaikan Git).
- Commit message: `feat: add RapidStart field issues guide, pre-upload checklist, and precheck script`.

### Power Automate dengan BC: modul 2.11b, cheatsheet #25, dan M12 — 2026-12-11

- Menambahkan modul **2.11b Power Automate dengan Business Central** (sidebar order 11.5): empat jenis cloud flow, pola "trigger record hanya mengirim Row Id → Get record (V3)", katalog trigger/action connector V3, tabel batasan (lebih dari 1.000 record/30 detik tidak memicu flow, throttling 300 panggilan/60 detik per koneksi, record < 8 MB, tanpa S2S, filter OData case sensitive, akses dibatasi admin), error handling (Configure run after, scope Try/Catch dengan `result()`, retry exponential), kerangka JSON *Peek code*, dan ekspresi tanggal UTC/WIB untuk filter `salesInvoices`. Lisensi automated flow ditandai `⚠️ Verifikasi` karena dua artikel resmi memberi penekanan berbeda.
- Menambahkan **Cheatsheet #25 Power Automate × BC** (satu halaman A4) dan latihan **M12 — Tiga flow Power Automate dengan error handling** (instant, automated, scheduled). Indeks Intermediate memuat 2.8b dan 2.11b sebagai modul pendalaman; 2.11 menautkan 2.11b/M12; indeks cheatsheet (24 cheatsheet), indeks latihan (M1–M12), landing (24 cheatsheet, 38 latihan), ProgressChecklist, dan `e2e/exercise-order.ui.ts` (M12 menuju Expert) diperbarui.
- Fakta diverifikasi ke Microsoft Learn: Power Automate overview, automated/instant flows, connector reference `dynamicssmbsaas`, troubleshoot flows, business events (preview), error handling dan scopes Power Automate, serta resource `salesInvoice` API v2.0.
- Commit message: `feat: add Power Automate guide, cheatsheet, and M12 exercise`.

### Microsoft Fabric: modul 5.8 dan latihan E7 — 2026-12-11

- Menambahkan modul opsional **5.8 Microsoft Fabric dan data Business Central**: analogi komponen Fabric (OneLake, capacity, workspace, lakehouse, warehouse, SQL analytics endpoint, mirroring), perbandingan opsi BC → Fabric (BC Mirroring preview, API + Data Factory/dataflow, Power BI dataflows, BACPAC, SQL Server mirroring untuk on-premises, bc2adls unsupported), diagram dan urutan setup open mirroring, tabel perilaku data (gabungan multi-company, penamaan huruf kecil, FlowField/BLOB tidak ikut, tanpa filter record, delete tersinkron, interval default 5 menit, maksimal 1.000 tabel, satu mirrored database per environment, tenant sama, aturan perubahan skema), biaya/akses/operasi (Stop vs Reset vs Reset table), dan query awal `INFORMATION_SCHEMA` di SQL endpoint. Nama tabel/kolom contoh ditandai `⚠️ Verifikasi`.
- Menambahkan latihan **E7 — PoC mirroring BC → Microsoft Fabric** (order 6.5, sebelum capstone) dengan template laporan PoC yang memisahkan fakta, asumsi, dan rekomendasi. Indeks modul opsional (delapan modul), indeks latihan Expert, ProgressChecklist (0/39, Level 3 0/8), dan cakupan modul opsional di AGENTS.md diperbarui.
- Fakta diverifikasi ke Microsoft Learn (sebagian *prerelease documentation*): admin-fabric, set up/manage mirroring, FAQ mirroring, extract data from BC, Fabric trial, lakehouse, dan open mirroring.
- Diagram Mermaid awal memakai `subgraph` dan gagal di-parse karena loader menggabungkan baris; diganti dengan node/edge biasa berakhiran `;`. Sekarang ketiga diagram baru (2.8b, 2.11b, 5.8) terverifikasi merender SVG.

### Verifikasi gabungan Fase B dan C — 2026-12-11

- Salinan Linux dari folder kerja: `bun run build` 168 halaman + Pagefind (4 warning lama: chunk size, i18n, 404, sitemap); `bun test` 3 lulus; 12 tes `examples/rapidstart` lulus; 0 tautan internal rusak di 167 halaman ber-`<main>`; seluruh file konten memiliki `last_verified`.
- Playwright Chromium headless (`chromiumSandbox: false` lewat config sementara) 60 lulus: `exercise-order.ui.ts` (3 tes) + Axe WCAG 2A/AA + 2.1A/AA, overflow body, error JS, dan render Mermaid pada 12 route × 1280/360 px × light/dark. PDF A4 cheatsheet #24 dan #25 masing-masing 1 halaman dan diperiksa visual.
- Batas: tidak ada flow Power Automate atau mirroring Fabric yang dieksekusi di tenant; suite Playwright penuh, Lighthouse, Firefox/WebKit, dan screen reader tidak diulang. Artefak di `.codex-tmp/phase-bc/` (diabaikan Git).

### E8 evaluasi agent/MCP dan pembaruan modul 5.7 — 2026-12-11

- Menambahkan latihan **E8 — Evaluasi Sales Order Agent, Payables Agent, dan MCP Server** (order 6.6, sebelum capstone): aturan main sebelum uji, 10 skenario sintetis, perilaku terdokumentasi (SOA selalu membuat quote dulu dan semua email keluar direview; Payables Agent hanya PDF, maksimal 10 lampiran, tidak memposting, vendor baru blocked), uji MCP Server read-only dari VS Code, dan laporan satu halaman.
- Menambahkan `examples/agent-eval/`: `summarize.py` (stdlib, Python 3.10+) yang menghitung pass rate, akurasi field, porsi intervensi, menit review, estimasi Copilot Credits, dan proyeksi bulanan; `credits.json` (tarif per event dari halaman consumption billing, diperiksa 2026-12-11); template `skenario-e8.csv`; `contoh-hasil-fiktif.csv` (angka karangan, ditandai jelas); README; dan 10 tes `unittest` yang mencocokkan contoh dokumentasi (SOA 14 Credits, faktur 3 baris 65 Credits).
- **Memperbarui modul 5.7**: tiga tautan resmi sudah 404 (`payables-agent-overview`, `dev-itpro/ai/mcp-server`, `dev-itpro/ai/agents-overview`) dan diganti URL aktif. Klaim lama bahwa kueri data MCP berstatus GA dikoreksi: dokumentasi terbaru menandai *Data Query Tools* sebagai preview, dengan konfigurasi default berupa discovery read-only. Ditambahkan detail Sales Order Agent, Payables Agent, tabel Copilot Credits, AI development toolkit (preview; permission efektif = irisan user dan agent), konfigurasi MCP (page 8350, MCP - Admin, Unblock Edit Tools, rencana monetisasi), contoh `.vscode/mcp.json`, dan bagian Contoh praktik.
- **Cheatsheet #13**: tautan `ai-overview` (mengarah ke halaman marketing text) dan `admin-consumption-billing` (404) diganti; ditambah tautan ke E8.
- Navigasi: indeks latihan Expert, indeks latihan (E4–E8), landing (39 latihan), ProgressChecklist (0/40, Level 3 0/9).
- Verifikasi: build 169 halaman + Pagefind; `bun test` 3 lulus; 10 tes `examples/agent-eval` dan 12 tes `examples/rapidstart` lulus; 0 tautan internal rusak di 168 halaman; Playwright Chromium headless 72 lulus (exercise-order + Axe WCAG 2A/AA + 2.1A/AA, overflow, error JS, dan render Mermaid pada 15 route × 1280/360 px × light/dark).
- Batas: tidak ada agent atau MCP Server yang dijalankan di tenant; tarif Credits bisa berubah. Artefak di `.codex-tmp/phase-e8/`.
- Commit message: `feat: add E8 agent evaluation exercise and kit, refresh AI module 5.7`.
