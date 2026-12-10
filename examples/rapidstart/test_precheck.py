"""Tes precheck.py memakai data contoh dan data sementara. Tidak butuh tenant BC."""

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from precheck import Checker, main, read_csv, upload_order

HERE = Path(__file__).parent
RULES = json.loads((HERE / "rules.json").read_text(encoding="utf-8"))
SAMPLE = HERE / "sample-data"


def findings_for(rules: dict, data_dir: Path):
    return Checker(rules, data_dir).run()


class SampleDataTests(unittest.TestCase):
    """Setiap error yang sengaja ditanam di sample-data harus tertangkap."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.findings = findings_for(RULES, SAMPLE)

    def has(self, category: int, file: str, row: int, column: str, text: str, severity: str = "ERROR") -> None:
        match = [f for f in self.findings
                 if (f.category, f.file, f.row, f.column, f.severity) == (category, file, row, column, severity)
                 and text in f.message]
        self.assertTrue(match, f"Temuan tidak ada: kat {category} {file} baris {row} {column} '{text}'")

    def test_kategori_1_dimensi(self) -> None:
        self.has(1, "reference/dimension-values.csv", 9, "Code", "terdaftar di dimensi RELASI")
        self.has(1, "customers.csv", 5, "RELASI", "wajib")
        self.has(1, "vendors.csv", 3, "AREA", "wajib")

    def test_kategori_2_tipe_item(self) -> None:
        self.has(2, "items.csv", 5, "Type", "bukan opsi valid")
        self.has(2, "items.csv", 6, "Type", "Service", severity="INFO")

    def test_kategori_3_format(self) -> None:
        self.has(3, "customers.csv", 3, "Address", "batas field 100")
        self.has(3, "customers.csv", 3, "Phone No.", "batas field 30")
        self.has(3, "customers.csv", 4, "E-Mail", "email tidak valid")
        self.has(3, "customers.csv", 6, "Payment Terms Code", "#N/A")
        self.has(3, "customers.csv", 8, "No.", "duplikat")

    def test_kategori_4_fixed_asset(self) -> None:
        self.has(4, "fa-depreciation-books.csv", 3, "Depreciation Starting Date", "serial")
        self.has(4, "fa-depreciation-books.csv", 3, "FA Posting Group", "KENDARAAN", severity="WARNING")
        self.has(4, "fa-depreciation-books.csv", 4, "Depreciation Method", "bukan opsi valid")
        self.has(4, "fixed-assets.csv", 4, "FA Class Code", "FA Class lain")

    def test_kategori_5_relasi(self) -> None:
        self.has(5, "items.csv", 3, "Vendor No.", "V-DEMO-099")
        self.has(5, "items.csv", 4, "Base Unit of Measure", "LUSIN")
        self.has(5, "customers.csv", 7, "Customer Posting Group", "spasi")

    def test_email_jamak_dengan_titik_koma_valid(self) -> None:
        bad = [f for f in self.findings if f.file == "vendors.csv" and f.row == 4 and f.column == "E-Mail"]
        self.assertEqual(bad, [])

    def test_exit_code_satu_jika_ada_error(self) -> None:
        with redirect_stdout(io.StringIO()):
            code = main(["--rules", str(HERE / "rules.json"), "--data", str(SAMPLE)])
        self.assertEqual(code, 1)


class UnitTests(unittest.TestCase):
    def test_csv_titik_koma_terbaca(self) -> None:
        rows = read_csv(SAMPLE / "vendors.csv")
        self.assertEqual(rows[0]["No."], "V-DEMO-001")
        self.assertEqual(len(rows[0]), 11)

    def test_urutan_upload_induk_sebelum_anak(self) -> None:
        order = upload_order(RULES)
        self.assertLess(order.index("vendors.csv"), order.index("items.csv"))
        self.assertLess(order.index("fixed-assets.csv"), order.index("fa-depreciation-books.csv"))

    def test_relasi_melingkar_ditolak(self) -> None:
        rules = {"tables": {
            "a.csv": {"columns": {"x": {"relation": {"file": "b.csv", "key": "k"}}}},
            "b.csv": {"columns": {"y": {"relation": {"file": "a.csv", "key": "k"}}}},
        }}
        with self.assertRaises(ValueError):
            upload_order(rules)

    def test_data_bersih_tanpa_temuan(self) -> None:
        rules = {"date_formats": ["%Y-%m-%d"], "tables": {"t.csv": {"key": ["No."], "columns": {
            "No.": {"type": "code", "max_len": 5, "required": True},
            "Tanggal": {"type": "date", "required": True},
        }}}}
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "t.csv").write_text("No.,Tanggal\nA1,2026-01-31\n", encoding="utf-8")
            self.assertEqual(findings_for(rules, Path(tmp)), [])

    def test_tanggal_format_lain_ditolak(self) -> None:
        rules = {"date_formats": ["%Y-%m-%d"], "tables": {"t.csv": {"columns": {
            "Tanggal": {"type": "date"}}}}}
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "t.csv").write_text("Tanggal\n31-01-2026\n", encoding="utf-8")
            found = findings_for(rules, Path(tmp))
        self.assertEqual(len(found), 1)
        self.assertIn("format tanggal", found[0].message)


if __name__ == "__main__":
    unittest.main()
