# Checklist Verifikasi & Kompilasi AL di Sandbox BC 29.x

Seluruh snippet AL di situs ini dibuat tanpa akses sandbox Business Central sehingga berstatus **`Belum dikompilasi`** (Aturan 8 di `docs/BC-CURRICULUM-PLAN.md`). Gunakan checklist ini di **VS Code + sandbox BC 29.x milik sendiri** sebelum menandai materi sebagai terverifikasi.

## Aturan Dasar Sandbox

- Gunakan **hanya sandbox** dengan data demo **CRONUS** — jangan pernah publish atau menguji ke environment Production.
- Gunakan prefix demo **`MYP`** dan rentang ID demo (misalnya `50100..50149` / `50200..50220`). Jangan memasukkan nama objek, ID range, skema, atau data milik kantor/klien ke repositori.
- Jangan menaruh tenant ID, client secret, atau kredensial di kode maupun file konfigurasi yang terlacak Git.

## Langkah Verifikasi di VS Code

1. **Siapkan proyek & `app.json` / `launch.json`**
   - Buat atau buka workspace AL (`Ctrl+Shift+P` → `AL: Go!`).
   - Pastikan `"runtime": "18.0"` (untuk BC 29.x) dan `"idRanges"` memakai rentang demo (`50100..50299`).
   - Arahkan `launch.json` ke sandbox CRONUS (`"environmentType": "Sandbox"`).
2. **Unduh symbols (`AL: Download Symbols`)**
   - Jalankan `Ctrl+Shift+P` → `AL: Download Symbols`.
   - Pastikan paket symbols (`System Application`, `Base Application`, `Application`) terunduh ke `.alpackages/` tanpa error.
3. **Cek ID range, prefix `MYP`, dan kompilasi**
   - Pastikan setiap objek (`Table`, `TableExtension`, `Page`, `PageExtension`, `Enum`, `Codeunit`, `Report`, `Query`, `PermissionSet`) memakai prefix `MYP` dan ID bebas konflik di sandbox.
   - Uji kompilasi (`Ctrl+Shift+B` / `AL: Package`). Untuk modul kualitas kode (`AL-3.4`), aktifkan juga `CodeCop`, `UICop`, dan `PerTenantExtensionCop`.
4. **Cocokkan signature event & namespace dengan symbols**
   - Buka **AL Explorer** di VS Code dan periksa objek standar target: Codeunit `80` (`"Sales-Post"`) dan `90` (`"Purch.-Post"`), termasuk namespace-nya (`Microsoft.Sales.Posting` / `Microsoft.Purchases.Posting`).
   - Cocokkan signature lengkap (nama parameter, tipe data, dan modifier `var`) terhadap symbols BC 29.x untuk:
     - `OnBeforePostSalesDoc` (`04-al-developer/al-2-intermediate/01-event-driven.mdx`, `02-posting-dokumen.mdx`, `cheatsheets/20-al-event-pola.mdx`)
     - `OnBeforeSalesInvHeaderInsert` (`04-al-developer/al-2-intermediate/02-posting-dokumen.mdx`)
     - `OnAfterPostSalesDoc` dan event publisher demo (`04-al-developer/al-2-intermediate/07-pola-extensible.mdx`)
   - Jika signature & namespace sudah cocok dengan symbols, perbarui atau hapus blok `:::caution[Verifikasi sandbox/symbols]` terkait.
5. **Publish ke sandbox & jalankan AL Test Tool**
   - Publish extension demo ke sandbox (`Ctrl+F5` atau `F5`) dan uji skenario positif/negatif di CRONUS (termasuk custom API page di `06-custom-api.mdx` / `e6-custom-api.md` serta latihan `AL1–AL9` dan Capstone AL di `src/content/docs/latihan/al/`).
   - Buka halaman **AL Test Tool** di sandbox, jalankan test codeunit (`AL-3.1`, latihan `AL7`, dan minimal 6 test pada Capstone AL), lalu pastikan seluruh test lulus (hijau).
6. **Perbarui status di file dokumentasi**
   - Setelah snippet pada suatu halaman benar-benar lolos kompilasi dan uji sandbox, ubah penanda:

     ```markdown
     :::caution[Belum dikompilasi]
     ```

     menjadi:

     ```markdown
     :::tip[Dikompilasi di 29.x — YYYY-MM-DD]
     ```

   - Perbarui kalimat status `Belum dikompilasi` pada halaman indeks/latihan yang bersangkutan, sesuaikan `last_verified` pada front-matter bila perlu, lalu jalankan `bun run build` untuk memastikan situs tetap valid.

## Daftar 36 File Berstatus `Belum dikompilasi`

Daftar berikut berasal dari pemindaian `src/content/docs/` (32 file dengan blok `:::caution[Belum dikompilasi]` dan 4 file indeks/latihan yang menyebut status `Belum dikompilasi` dalam teks):

### Track 3B (Integrasi & API) — 2 file

- [ ] `src/content/docs/03-expert/integrasi-api/06-custom-api.mdx`
- [ ] `src/content/docs/latihan/expert/e6-custom-api.md` *(status dalam teks)*

### AL-1 Fundamentals — 8 file

- [ ] `src/content/docs/04-al-developer/al-1-fundamentals/index.md` *(status dalam teks)*
- [ ] `src/content/docs/04-al-developer/al-1-fundamentals/01-extension-model.mdx`
- [ ] `src/content/docs/04-al-developer/al-1-fundamentals/02-environment-dev.mdx`
- [ ] `src/content/docs/04-al-developer/al-1-fundamentals/03-dasar-bahasa.mdx`
- [ ] `src/content/docs/04-al-developer/al-1-fundamentals/04-objek-inti.mdx`
- [ ] `src/content/docs/04-al-developer/al-1-fundamentals/05-akses-data.mdx`
- [ ] `src/content/docs/04-al-developer/al-1-fundamentals/06-permission-setup.mdx`
- [ ] `src/content/docs/04-al-developer/al-1-fundamentals/07-debug-pertama.mdx`

### AL-2 Intermediate — 10 file

- [ ] `src/content/docs/04-al-developer/al-2-intermediate/index.md` *(status dalam teks)*
- [ ] `src/content/docs/04-al-developer/al-2-intermediate/01-event-driven.mdx` *(cek `OnBeforePostSalesDoc`)*
- [ ] `src/content/docs/04-al-developer/al-2-intermediate/02-posting-dokumen.mdx` *(cek `OnBeforePostSalesDoc`, `OnBeforeSalesInvHeaderInsert`, `OnAfterPostSalesDoc`)*
- [ ] `src/content/docs/04-al-developer/al-2-intermediate/03-page-lanjutan.mdx`
- [ ] `src/content/docs/04-al-developer/al-2-intermediate/04-report.mdx`
- [ ] `src/content/docs/04-al-developer/al-2-intermediate/05-performa-dasar.mdx`
- [ ] `src/content/docs/04-al-developer/al-2-intermediate/06-keamanan-error.mdx`
- [ ] `src/content/docs/04-al-developer/al-2-intermediate/07-pola-extensible.mdx`
- [ ] `src/content/docs/04-al-developer/al-2-intermediate/08-http-json.mdx`
- [ ] `src/content/docs/04-al-developer/al-2-intermediate/09-custom-api-page.mdx`

### AL-3 Advanced — 8 file

- [ ] `src/content/docs/04-al-developer/al-3-advanced/01-testing.mdx`
- [ ] `src/content/docs/04-al-developer/al-3-advanced/02-debug-diagnosa.mdx`
- [ ] `src/content/docs/04-al-developer/al-3-advanced/03-siklus-hidup-upgrade.mdx`
- [ ] `src/content/docs/04-al-developer/al-3-advanced/04-kualitas-kode.mdx`
- [ ] `src/content/docs/04-al-developer/al-3-advanced/05-performa-background.mdx`
- [ ] `src/content/docs/04-al-developer/al-3-advanced/06-devops.mdx`
- [ ] `src/content/docs/04-al-developer/al-3-advanced/07-pte-vs-appsource.mdx`
- [ ] `src/content/docs/04-al-developer/al-3-advanced/08-ai-di-al.mdx`

### Cheatsheets (`#10`, `#17–#22`, dan indeks) — 8 file

- [ ] `src/content/docs/cheatsheets/index.md` *(status dalam teks)*
- [ ] `src/content/docs/cheatsheets/10-al.mdx`
- [ ] `src/content/docs/cheatsheets/17-al-project.mdx`
- [ ] `src/content/docs/cheatsheets/18-al-syntax.mdx`
- [ ] `src/content/docs/cheatsheets/19-al-record-filter.mdx`
- [ ] `src/content/docs/cheatsheets/20-al-event-pola.mdx` *(cek `OnBeforePostSalesDoc`)*
- [ ] `src/content/docs/cheatsheets/21-al-testing-debugging.mdx`
- [ ] `src/content/docs/cheatsheets/22-al-upgrade-release.mdx`

### Latihan & Capstone AL (praktik sandbox pendamping)

Selain 36 file di atas, jalankan praktik implementasi serta AL Test Tool pada folder `src/content/docs/latihan/al/`:
- `al1-hello-extension.md` s.d. `al9-ci-pipeline.md`
- `capstone-al-invoice-staging.md` (Capstone AL — Vendor Invoice Staging, rentang demo `50200–50220`, minimal 6 unit test hijau)
