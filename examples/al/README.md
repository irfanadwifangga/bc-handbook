# Contoh Kerangka Proyek AL (Demo `MYP` — BC 29.x)

> **PERINGATAN KERAS — STATUS: BELUM DIKOMPILASI**  
> Seluruh kode AL di folder `examples/al/` disusun tanpa akses sandbox Business Central dan **BELUM DIKOMPILASI maupun DIUJI** (`Aturan 8` pada `docs/BC-CURRICULUM-PLAN.md`).  
> Signature event (khususnya `OnBeforePostSalesDoc` pada Codeunit `80 "Sales-Post"`), anchor kontrol page, namespace, dan ketersediaan ID range **wajib** dicocokkan langsung dengan symbols BC 29.x di sandbox milikmu sebelum dijalankan.

## Struktur Folder

- `app.json` — manifest proyek demo (`"runtime": "18.0"` untuk BC 29.x, prefix `MYP`, `idRanges`: `50100..50149`).
- `.vscode/launch.json` — konfigurasi publish/debug ke Cloud Sandbox CRONUS memakai placeholder `<TENANT_ID>` dan `<ENV>`.
- `ruleset.json` — contoh ruleset analyzer (`CodeCop`, `UICop`, `PerTenantExtensionCop`).
- `src/MYPCustomerExt.TableExt.al` — menambah field `"MYP Internal Note"` pada tabel `Customer`.
- `src/MYPCustomerCardExt.PageExt.al` — menampilkan field `"MYP Internal Note"` di `Customer Card`.
- `src/MYPSalesPostEvents.Codeunit.al` — contoh `EventSubscriber` sebelum posting penjualan memakai `ErrorInfo`.
- `src/MYPPermissionSet.PermissionSet.al` — contoh permission set minimal (`Assignable = true`).
- `test/MYPCustomerTest.Codeunit.al` — contoh test codeunit (`Subtype = Test`) pola Given/When/Then.

## Cara Buka dan Uji di VS Code (Sandbox CRONUS)

1. **Salin folder ke workspace latihan lokal** (atau buka folder ini di VS Code dengan ekstensi **AL Language** terpasang).
2. **Ganti placeholder aman sebelum kompilasi:**
   - Pada `app.json`, ganti `"<APP_ID_GUID>"` dengan GUID baru milikmu (misalnya via PowerShell `[guid]::NewGuid()`) serta pastikan rentang `50100..50149` tidak bentrok dengan extension lain di sandbox.
   - Pada `.vscode/launch.json`, ganti `"<TENANT_ID>"` dan `"<ENV>"` dengan tenant dan nama **Sandbox** CRONUS milikmu. Pastikan di Admin Center tipe environment adalah **Sandbox**, bukan Production.
   - **Jangan pernah** menaruh password, client secret, atau data klien nyata ke repo Git.
3. **Unduh symbols:** tekan `Ctrl+Shift+P` → pilih **`AL: Download Symbols`**. Tunggu sampai paket symbols BC 29.x selesai terunduh ke `.alpackages/`.
4. **Cocokkan symbols & analyzer:** buka **AL Explorer** (`Ctrl+Alt+E`), periksa signature `OnBeforePostSalesDoc` pada `Codeunit::"Sales-Post"`, lalu jalankan build (`Ctrl+Shift+B`) untuk memeriksa warning/error dari `ruleset.json`.
5. **Publish & Debug (`F5` / `Ctrl+F5`):** uji di company **CRONUS** dengan mengisi/mengosongkan field `"MYP Internal Note"` pada Customer Card, lalu jalankan `MYP Customer Test` melalui **AL Test Tool** di sandbox.
