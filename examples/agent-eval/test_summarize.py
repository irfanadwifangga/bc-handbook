"""Tes summarize.py dengan data fiktif. Tidak butuh tenant BC."""

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from summarize import DataError, build_report, credits_for, load_rows, main, parse_events

HERE = Path(__file__).parent
CREDITS = {k: v for k, v in json.loads((HERE / "credits.json").read_text(encoding="utf-8")).items()
           if not k.startswith("_")}
HEADER = "id,agen,kategori,skenario,expected,status,field_benar,field_total,field_dikoreksi,intervensi,menit_review,jenis_gagal,events,catatan\n"


def write_csv(tmp: str, body: str) -> Path:
    path = Path(tmp, "hasil.csv")
    path.write_text(HEADER + body, encoding="utf-8")
    return path


class CreditTests(unittest.TestCase):
    def test_alur_khas_sales_order_agent_14_credits(self) -> None:
        # Alur khas di dokumentasi: analisis email + cek stok + quote + balasan = 2+5+5+2.
        rows = load_rows(HERE / "contoh-hasil-fiktif.csv", CREDITS)
        soa01 = next(r for r in rows if r.id == "SOA-01")
        self.assertEqual(credits_for(soa01, CREDITS), 14)

    def test_payables_faktur_3_baris_65_credits(self) -> None:
        # Contoh dokumentasi: 50 per faktur + 5 per baris.
        rows = load_rows(HERE / "contoh-hasil-fiktif.csv", CREDITS)
        pay01 = next(r for r in rows if r.id == "PAY-01")
        self.assertEqual(credits_for(pay01, CREDITS), 65)

    def test_multiplier_event(self) -> None:
        self.assertEqual(parse_events("process_invoice;process_invoice_line*3", 2),
                         {"process_invoice": 1, "process_invoice_line": 3})


class ReportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        rows = load_rows(HERE / "contoh-hasil-fiktif.csv", CREDITS)
        cls.report = build_report(rows, CREDITS, {"sales_order_agent": 100, "payables_agent": 100}, 0.9)

    def test_metrik_utama(self) -> None:
        self.assertIn("| Skenario dijalankan / total | 5 / 5 | 4 / 5 |", self.report)
        self.assertIn("| Akurasi field | 92.5% | 84.8% |", self.report)
        self.assertIn("| Copilot Credits per skenario (rata-rata) | 14.0 | 60.0 |", self.report)
        self.assertIn("1,400 (100 dokumen)", self.report)

    def test_indikasi_ambang_dan_skenario_belum_jalan(self) -> None:
        self.assertIn("1 skenario belum dijalankan", self.report)
        self.assertIn("akurasi field di bawah ambang 90.0%", self.report)

    def test_template_kosong_tanpa_angka(self) -> None:
        rows = load_rows(HERE / "skenario-e8.csv", CREDITS)
        report = build_report(rows, CREDITS, {}, None)
        self.assertIn("| Skenario dijalankan / total | 0 / 5 | 0 / 5 |", report)
        self.assertIn("| Pass rate | - | - |", report)


class ValidationTests(unittest.TestCase):
    def assert_error(self, body: str, text: str) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(DataError) as caught:
                load_rows(write_csv(tmp, body), CREDITS)
        self.assertIn(text, str(caught.exception))

    def test_field_benar_melebihi_total(self) -> None:
        self.assert_error("X,payables_agent,normal,s,e,Pass,5,4,0,tidak,1,,process_invoice,\n", "lebih besar")

    def test_event_tidak_dikenal(self) -> None:
        self.assert_error("X,payables_agent,normal,s,e,Pass,1,1,0,tidak,1,,analyze_email,\n", "event tidak dikenal")

    def test_status_tidak_dikenal(self) -> None:
        self.assert_error("X,payables_agent,normal,s,e,Lulus,1,1,0,tidak,1,,process_invoice,\n", "status")

    def test_cli_exit_code_2_saat_data_salah(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(tmp, "X,agen_lain,normal,s,e,Pass,1,1,0,tidak,1,,x,\n")
            with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
                code = main(["--hasil", str(path), "--credits", str(HERE / "credits.json")])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
