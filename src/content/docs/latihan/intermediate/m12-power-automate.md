---
title: "M12 — Tiga flow Power Automate dengan error handling"
bc_version_verified: "29.x"
last_verified: "2026-12-11"
level: Intermediate
sidebar:
  order: 12
---

**Estimasi waktu:** 120 menit. **Tujuan:** Membuat satu flow instant, satu automated, dan satu scheduled terhadap company sandbox, masing-masing dengan cabang error yang terbukti jalan.

## Prasyarat

Baca [2.11b Power Automate dengan BC](/02-intermediate/11b-power-automate/) dan [Cheatsheet #25](/cheatsheets/25-power-automate/). Kamu butuh environment **sandbox**, company latihan, akses Power Automate (cek dengan admin bila menu **Automate** tidak muncul), dan penerima uji yaitu email atau chat Teams milikmu sendiri. Jangan memakai company produksi atau mengirim ke customer asli.

## Langkah

1. **Flow A, instant.** Dari daftar **Sales Invoices**, buat flow *For a selected record (V3)* dengan `Page or table` = `TABLE36`. Langkah berikutnya: *Get record (V3)* (tabel `salesInvoices`), *Get url (V3)*, lalu kirim email ke dirimu berisi nomor invoice, nama customer, total, dan link. Pastikan flow muncul di menu **Automate** pada card Sales Invoice, tapi **tidak** di halaman Customer.
2. **Flow B, automated.** Trigger *When a record is created (V3)* untuk tabel `customers` → *Get record (V3)* → *Get adaptive card (V3)* → posting ke chat Teams uji. Bungkus semua langkah setelah trigger di scope `Try`, lalu buat scope `Catch` (*run after*: `Failed`, `TimedOut`) yang mengirim pesan berisi nama flow, ID run, dan nama action yang gagal dari `result('Try')`.
3. **Flow C, scheduled.** *Recurrence* harian → *Find records (V3)* tabel `salesInvoices`, filter `status eq 'Open' and dueDate lt <hari ini>` (pakai ekspresi tanggal WIB), `$top` = 50 → *Create HTML table* → email ke dirimu dengan jumlah invoice di subjek. Jalankan sekali secara manual (*Test*).
4. **Uji error.** Picu kegagalan terkontrol di flow B, misalnya isi *Row id* dengan teks tetap yang salah, lalu buat customer uji. Pastikan run berstatus gagal di `Try` dan pesan `Catch` terkirim. Kembalikan ke kondisi benar.
5. **Uji batas.** Buat 3 customer sekaligus lewat Edit in Excel. Catat berapa run flow B yang muncul. Lalu jelaskan dengan kalimatmu sendiri kenapa trigger record tidak cocok untuk import ribuan record.
6. **Dokumentasi.** Isi deskripsi ketiga flow: owner, tujuan, trigger, penerima, risiko, dan cara mematikan.

## Kriteria lulus

- Flow A hanya muncul di halaman Sales Invoice dan email berisi link yang membuka invoice yang benar.
- Flow B menghasilkan satu kartu per customer baru, dan cabang `Catch` terbukti jalan pada uji error.
- Flow C menampilkan daftar invoice jatuh tempo yang cocok dengan filter manual di BC, dengan jumlah yang sama.
- Kamu bisa menjelaskan pola "trigger hanya Row Id → Get record", batas 1.000 record/30 detik, throttling 300 panggilan/menit, dan siapa yang "menjalankan" flow (pemilik koneksi).

## Hint

<details><summary>Lihat hint</summary>

Kalau flow C mengembalikan 0 record padahal ada invoice terlambat, cek tiga hal: nilai `status` (huruf besar-kecil berpengaruh), format tanggal `yyyy-MM-dd` tanpa tanda kutip untuk field bertipe date, dan apakah tanggal "hari ini" dihitung dalam UTC atau WIB.

</details>

## Sumber resmi

- [Create automated flows](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/powerplatform/automate-workflows) · [Create instant flows](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/powerplatform/instant-flows).
- [Business Central connector reference](https://learn.microsoft.com/en-us/connectors/dynamicssmbsaas/).
- [Use robust error handling](https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/error-handling).

Latihan belum dieksekusi penulis. Kriteria di atas adalah target praktik kamu, bukan hasil lulus yang diklaim situs.
