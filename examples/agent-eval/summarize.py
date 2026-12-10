"""Ringkas hasil evaluasi agen BC (latihan E8) menjadi laporan Markdown satu halaman.

Input: CSV log skenario (lihat skenario-e8.csv) dan credits.json (tarif Copilot Credits).
Tidak ada koneksi ke BC. Python 3.10+, hanya standard library.

Contoh:
    uv run --no-project python examples/agent-eval/summarize.py \
        --hasil examples/agent-eval/contoh-hasil-fiktif.csv \
        --credits examples/agent-eval/credits.json \
        --volume sales_order_agent=100 --volume payables_agent=100 \
        --min-akurasi 0.9
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

STATUS_VALID = {"Pass", "Fail", "Blocked", "Belum dijalankan"}
REQUIRED_COLUMNS = [
    "id", "agen", "kategori", "skenario", "status", "field_benar", "field_total",
    "field_dikoreksi", "intervensi", "menit_review", "jenis_gagal", "events",
]


class DataError(ValueError):
    """Isi CSV tidak valid. Pesan selalu menyebut nomor baris."""


@dataclass
class Row:
    line: int
    id: str
    agen: str
    kategori: str
    status: str
    field_benar: int
    field_total: int
    field_dikoreksi: int
    intervensi: bool
    menit_review: float
    jenis_gagal: str
    events: dict[str, int]


@dataclass
class AgentSummary:
    agen: str
    rows: list[Row] = field(default_factory=list)

    @property
    def executed(self) -> list[Row]:
        return [r for r in self.rows if r.status != "Belum dijalankan"]

    def rate(self, status: str) -> float | None:
        done = self.executed
        return sum(r.status == status for r in done) / len(done) if done else None

    @property
    def field_accuracy(self) -> float | None:
        total = sum(r.field_total for r in self.executed)
        return sum(r.field_benar for r in self.executed) / total if total else None

    @property
    def correction_rate(self) -> float | None:
        total = sum(r.field_total for r in self.executed)
        return sum(r.field_dikoreksi for r in self.executed) / total if total else None

    @property
    def intervention_rate(self) -> float | None:
        done = self.executed
        return sum(r.intervensi for r in done) / len(done) if done else None

    @property
    def review_minutes(self) -> tuple[float, float] | None:
        values = [r.menit_review for r in self.executed]
        return (statistics.mean(values), statistics.median(values)) if values else None


def parse_events(raw: str, line: int) -> dict[str, int]:
    """'analyze_email;process_invoice_line*3' -> {'analyze_email': 1, 'process_invoice_line': 3}"""
    events: dict[str, int] = Counter()
    for part in [p.strip() for p in raw.split(";") if p.strip()]:
        name, _, times = part.partition("*")
        try:
            count = int(times) if times else 1
        except ValueError as exc:
            raise DataError(f"baris {line}: jumlah event '{part}' bukan angka") from exc
        if count < 0:
            raise DataError(f"baris {line}: jumlah event negatif '{part}'")
        events[name.strip()] += count
    return dict(events)


def to_int(value: str, column: str, line: int) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise DataError(f"baris {line}: kolom '{column}' harus bilangan bulat, dapat '{value}'") from exc
    if number < 0:
        raise DataError(f"baris {line}: kolom '{column}' tidak boleh negatif")
    return number


def load_rows(path: Path, credits: dict[str, dict[str, int]]) -> list[Row]:
    text = path.read_text(encoding="utf-8-sig")
    reader = csv.DictReader(text.splitlines())
    missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
    if missing:
        raise DataError(f"kolom tidak ada: {', '.join(missing)}")

    rows: list[Row] = []
    for line, raw in enumerate(reader, start=2):
        status = raw["status"].strip()
        agen = raw["agen"].strip()
        if status not in STATUS_VALID:
            raise DataError(f"baris {line}: status '{status}' tidak dikenal ({', '.join(sorted(STATUS_VALID))})")
        if agen not in credits:
            raise DataError(f"baris {line}: agen '{agen}' tidak ada di credits.json")

        executed = status != "Belum dijalankan"
        benar = to_int(raw["field_benar"] or "0", "field_benar", line) if executed else 0
        total = to_int(raw["field_total"] or "0", "field_total", line) if executed else 0
        koreksi = to_int(raw["field_dikoreksi"] or "0", "field_dikoreksi", line) if executed else 0
        if benar > total:
            raise DataError(f"baris {line}: field_benar ({benar}) lebih besar dari field_total ({total})")

        events = parse_events(raw["events"], line) if executed else {}
        unknown = sorted(set(events) - set(credits[agen]))
        if unknown:
            raise DataError(f"baris {line}: event tidak dikenal untuk {agen}: {', '.join(unknown)}")

        try:
            minutes = float(raw["menit_review"] or 0) if executed else 0.0
        except ValueError as exc:
            raise DataError(f"baris {line}: menit_review harus angka") from exc

        rows.append(Row(
            line=line, id=raw["id"].strip(), agen=agen, kategori=raw["kategori"].strip(),
            status=status, field_benar=benar, field_total=total, field_dikoreksi=koreksi,
            intervensi=raw["intervensi"].strip().lower() == "ya", menit_review=minutes,
            jenis_gagal=raw["jenis_gagal"].strip(), events=events,
        ))
    return rows


def credits_for(row: Row, credits: dict[str, dict[str, int]]) -> int:
    table = credits[row.agen]
    return sum(table[name] * count for name, count in row.events.items())


def pct(value: float | None) -> str:
    return "-" if value is None else f"{value * 100:.1f}%"


def build_report(rows: list[Row], credits: dict[str, dict[str, int]], volume: dict[str, int],
                 min_accuracy: float | None) -> str:
    groups: dict[str, AgentSummary] = defaultdict(lambda: AgentSummary(""))
    for r in rows:
        groups[r.agen].agen = r.agen
        groups[r.agen].rows.append(r)

    out = ["# Laporan evaluasi agen (E8)", "",
           "> Ringkasan otomatis dari log skenario. Angka hanya mewakili skenario yang dijalankan,",
           "> bukan jaminan performa di data produksi.", ""]
    out += ["| Metrik | " + " | ".join(groups) + " |", "| --- |" + " --- |" * len(groups)]

    def line(label: str, fn) -> None:
        out.append(f"| {label} | " + " | ".join(fn(s) for s in groups.values()) + " |")

    line("Skenario dijalankan / total", lambda s: f"{len(s.executed)} / {len(s.rows)}")
    line("Pass / Fail / Blocked", lambda s: " / ".join(str(sum(r.status == st for r in s.executed)) for st in ("Pass", "Fail", "Blocked")))
    line("Pass rate", lambda s: pct(s.rate("Pass")))
    line("Akurasi field", lambda s: pct(s.field_accuracy))
    line("Field dikoreksi manual", lambda s: pct(s.correction_rate))
    line("Skenario butuh intervensi", lambda s: pct(s.intervention_rate))
    line("Menit review (rata-rata / median)", lambda s: "-" if s.review_minutes is None else f"{s.review_minutes[0]:.1f} / {s.review_minutes[1]:.1f}")

    def credit_avg(s: AgentSummary) -> float | None:
        done = s.executed
        return statistics.mean(credits_for(r, credits) for r in done) if done else None

    line("Copilot Credits per skenario (rata-rata)", lambda s: "-" if credit_avg(s) is None else f"{credit_avg(s):.1f}")
    if volume:
        line("Proyeksi Credits / bulan", lambda s: "-" if credit_avg(s) is None or s.agen not in volume
             else f"{credit_avg(s) * volume[s.agen]:,.0f} ({volume[s.agen]} dokumen)")

    out += ["", "## Kasus gagal & intervensi", ""]
    for s in groups.values():
        failures = Counter(r.jenis_gagal or "(tanpa kategori)" for r in s.executed if r.status != "Pass")
        if failures:
            detail = ", ".join(f"{name} ×{count}" for name, count in failures.most_common())
            out.append(f"- **{s.agen}**: {detail}")
        else:
            out.append(f"- **{s.agen}**: tidak ada kegagalan pada skenario yang dijalankan.")

    out += ["", "## Indikasi (bukan keputusan)", ""]
    for s in groups.values():
        notes = []
        if len(s.executed) < len(s.rows):
            notes.append(f"{len(s.rows) - len(s.executed)} skenario belum dijalankan")
        if min_accuracy is not None and s.field_accuracy is not None and s.field_accuracy < min_accuracy:
            notes.append(f"akurasi field di bawah ambang {pct(min_accuracy)}")
        edge = [r for r in s.executed if r.kategori == "tepi"]
        if edge and all(r.status != "Pass" for r in edge):
            notes.append("semua kasus tepi gagal atau blocked")
        out.append(f"- **{s.agen}**: " + ("; ".join(notes) if notes else "tidak ada catatan otomatis") + ".")

    out += ["", "## Diisi manual", "",
            "- Rekomendasi: lanjut ke UAT terbatas / perlu perbaikan data master / belum layak, beserta alasannya.",
            "- Risiko & kontrol: mailbox, permission agen, human review, biaya.",
            "- Batasan evaluasi: jumlah skenario, bahasa, data sintetis vs nyata.", ""]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ringkas log evaluasi agen BC (E8).")
    parser.add_argument("--hasil", type=Path, required=True)
    parser.add_argument("--credits", type=Path, required=True)
    parser.add_argument("--volume", action="append", default=[], help="agen=jumlah_dokumen_per_bulan")
    parser.add_argument("--min-akurasi", type=float, default=None, help="ambang akurasi field, 0-1")
    parser.add_argument("--out", type=Path, help="tulis laporan ke file Markdown")
    args = parser.parse_args(argv)

    try:
        credits = {k: v for k, v in json.loads(args.credits.read_text(encoding="utf-8")).items() if not k.startswith("_")}
        volume: dict[str, int] = {}
        for item in args.volume:
            name, _, number = item.partition("=")
            if name not in credits or not number.isdigit():
                raise DataError(f"--volume tidak valid: '{item}'")
            volume[name] = int(number)
        rows = load_rows(args.hasil, credits)
    except (DataError, OSError, json.JSONDecodeError) as exc:
        print(f"Gagal: {exc}", file=sys.stderr)
        return 2

    report = build_report(rows, credits, volume, args.min_akurasi)
    if args.out:
        args.out.write_text(report, encoding="utf-8")
        print(f"Laporan ditulis ke {args.out}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
