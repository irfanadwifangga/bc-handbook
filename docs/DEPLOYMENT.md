# Panduan Deploy ke Vercel

Dokumen ini menjelaskan konfigurasi deployment **BC Handbook** ke **Vercel**. Agen tidak melakukan `git push` atau deploy otomatis; seluruh publikasi dikendalikan oleh pemilik repositori.

## Konfigurasi Proyek di Vercel

| Pengaturan | Nilai |
|---|---|
| Framework Preset | **Astro** |
| Install Command | `bun install` |
| Build Command | `bun run build` |
| Output Directory | `dist` |

`bun run build` menjalankan `astro build` yang sekaligus membangun seluruh halaman statis Starlight dan indeks pencarian Pagefind di folder `dist/`.

## Environment Variables (`site` & Sitemap)

`astro.config.mjs` membaca URL situs secara opsional dengan urutan prioritas berikut:

```js
const site =
  process.env.SITE_URL ||
  (process.env.VERCEL_PROJECT_PRODUCTION_URL
    ? 'https://' + process.env.VERCEL_PROJECT_PRODUCTION_URL
    : undefined);
```

- **`VERCEL_PROJECT_PRODUCTION_URL`** — disetel otomatis oleh Vercel (tanpa skema `https://`). Ketika dideploy ke Vercel, fallback `'https://' + process.env.VERCEL_PROJECT_PRODUCTION_URL` otomatis mengisi opsi `site` agar `@astrojs/sitemap` bawaan Starlight menghasilkan `sitemap-index.xml`.
- **`SITE_URL`** *(opsional)* — isi di Project Settings → Environment Variables Vercel jika kamu memakai custom domain atau ingin menimpa URL production bawaan. Sertakan skema lengkap (contoh: `https://bc-handbook.domainkamu.com`).
- **Build lokal** — jika `SITE_URL` dan `VERCEL_PROJECT_PRODUCTION_URL` tidak disetel, `site` dibiarkan tidak terisi (`undefined`) sehingga build lokal tidak menanam URL palsu ke hasil `dist/`.

## Verifikasi Build & Preview Lokal

Jalankan dari root repositori sebelum melakukan push/deploy:

```powershell
bun install
bun test
bun run build
bun run preview
```

1. `bun run preview` menjalankan server preview lokal untuk memeriksa hasil build di `dist/`. Hentikan server dengan `Ctrl+C` setelah selesai.
2. Untuk menguji pembentukan `sitemap-index.xml` secara lokal, set `SITE_URL` sementara lalu hapus kembali setelah uji:

```powershell
$env:SITE_URL = 'https://contoh-preview.vercel.app'
bun run build
Remove-Item Env:SITE_URL
```

## Checklist Sebelum Deploy

- Pastikan tidak ada secret, token API, tenant ID, atau file `.env` yang ikut ter-commit.
- Pastikan `bun test` dan `bun run build` lulus tanpa error.
- Jika mengubah layout, CSS, atau komponen, jalankan juga verifikasi browser sesuai [`docs/DEVELOPMENT.md`](./DEVELOPMENT.md).
