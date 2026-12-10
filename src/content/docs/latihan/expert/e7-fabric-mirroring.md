---
title: "E7 — PoC mirroring BC → Microsoft Fabric"
bc_version_verified: "29.x"
last_verified: "2026-12-11"
level: Expert
sidebar:
  order: 6.5
---

**Estimasi waktu:** 3–4 jam (di luar waktu tunggu snapshot awal). **Tujuan:** Membuktikan alur mirroring BC → Fabric di sandbox, mengukur perilakunya, dan menuliskan hasil PoC yang bisa dibaca tim teknis maupun manajemen.

## Prasyarat

Baca [5.8 Microsoft Fabric dan data BC](/05-modul-opsional/08-microsoft-fabric/). Kamu butuh:

- BC **online sandbox** versi 29.1+ dengan data demo.
- Workspace Fabric dengan capacity aktif atau **trial**, di tenant Entra yang sama, dengan role minimal *Member*.
- Admin tenant yang bisa membuat service principal.
- Izin install extension di sandbox.

Koordinasikan capacity dan subscription dengan pemiliknya. Jangan memakai environment produksi.

## Langkah

1. **Rencana PoC (sebelum menyentuh sistem).** Tulis tujuan, pertanyaan yang harus dijawab, tabel yang dipilih (mulai dari 4–6 tabel), company yang dipilih, dan kriteria berhasil. Contoh pertanyaan: berapa latensi, apakah data lengkap, field apa yang hilang, berapa effort setup.
2. **Setup.** Buat mirrored database, buat service principal *Dynamics 365 Business Central Fabric Export* dan beri role Contributor, install extension, jalankan **Connect to Microsoft Fabric (Preview)**, pilih company dan tabel, lalu **Start synchronization**. Catat setiap kendala beserta solusinya.
3. **Validasi kelengkapan.** Di SQL analytics endpoint, jalankan query `INFORMATION_SCHEMA` untuk melihat tabel dan kolom. Bandingkan jumlah record per company dengan BC (filter list atau *Find entries*).
4. **Ukur latensi.** Ubah 1 record, buat 1 record baru, dan hapus 1 record uji di BC. Catat jam perubahan dan jam data terlihat di Fabric, ulangi minimal 3 kali, lalu hitung rata-ratanya. Bandingkan dengan nilai *Minutes Between Exports*.
5. **Cari gap.** Pilih satu laporan yang biasa dipakai, misalnya saldo piutang per customer. Identifikasi field mana yang FlowField dan tidak termirror, lalu tulis query pengganti dari tabel detail.
6. **Uji operasi.** Coba **Stop synchronization** lalu **Start** lagi dan pastikan tidak perlu reconnect. Coba **Reset table** pada satu tabel dan amati snapshot ulangnya. **Jangan** menjalankan **Reset** penuh kecuali memang mengakhiri PoC.
7. **Bandingkan dengan jalur API.** Tulis 1 paragraf perbandingan dengan alternatif API + Data Factory/dataflow untuk kasus yang sama: effort, kontrol transformasi, deteksi delete, dan biaya.
8. **Laporan PoC.** Isi template di bawah, lalu bersihkan resource: hentikan sinkronisasi dan hapus mirrored database jika PoC selesai.

### Template laporan PoC (ringkas)

| Bagian | Isi |
| --- | --- |
| Tujuan & ruang lingkup | Environment, company, tabel, periode uji. |
| Arsitektur | Diagram alur BC → Entra → Fabric → Power BI. |
| Hasil teknis | Kelengkapan record, latensi rata-rata, perilaku delete, gap FlowField/BLOB, kendala setup. |
| Hasil bisnis | Laporan apa yang jadi mungkin, effort setup vs pipeline API, perkiraan biaya capacity, risiko preview. |
| Keamanan | Siapa yang bisa membaca data di Fabric, service principal yang dibuat. |
| Rekomendasi | Lanjut / tidak / syarat, plus next steps. |
| Batasan PoC | Apa yang **tidak** diuji (volume besar, multi-environment, produksi). |

## Kriteria lulus

- Sinkronisasi berjalan dan jumlah record di Fabric cocok dengan BC untuk tabel dan company yang dipilih.
- Latensi terukur minimal 3 kali dan dibandingkan dengan interval export.
- Minimal satu gap FlowField teridentifikasi beserta query pengganti.
- Perbedaan **Stop**, **Reset table**, dan **Reset** bisa dijelaskan dengan bukti dari uji.
- Laporan PoC memisahkan **fakta** (hasil uji), **asumsi**, dan **opini/rekomendasi**.

## Hint

<details><summary>Lihat hint</summary>

Kalau **Setup Complete** tidak tercentang setelah *Refresh page*, cek **Fabric Synchronization Overview** untuk pesan error. Penyebab umumnya adalah service principal yang belum punya role di workspace, Object ID yang tertukar dengan client ID, capacity yang di-pause, atau extension yang perlu diperbarui.

</details>

## Sumber resmi

- [Set up data mirroring](https://learn.microsoft.com/en-us/dynamics365/business-central/admin-set-up-fabric-mirroring).
- [Manage synchronization](https://learn.microsoft.com/en-us/dynamics365/business-central/admin-manage-fabric-export).
- [FAQ about mirroring Business Central data to Microsoft Fabric](https://learn.microsoft.com/en-us/dynamics365/business-central/fabric-faq).

Latihan belum dieksekusi penulis. Fitur berstatus preview. Kriteria di atas adalah target praktik kamu, bukan hasil yang diklaim situs.
