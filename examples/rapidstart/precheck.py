"""Pre-check data master sebelum diimpor ke Configuration Package (RapidStart).

Script ini hanya membaca file CSV hasil ekspor Excel dan melaporkan temuan.
Tidak ada koneksi ke Business Central dan tidak ada file yang diubah.

Asumsi:
- Python 3.10+, hanya standard library (tanpa dependency).
- Setiap tabel BC = satu file CSV (UTF-8, pemisah koma atau titik koma).
- Aturan per kolom (panjang, wajib, relasi, dimensi) ditulis di rules.json.
  Panjang field di rules.json adalah nilai yang perlu kamu cocokkan dengan
  sandbox sendiri; lihat README.md bagian "Verifikasi panjang field".

Contoh:
    uv run --no-project python examples/rapidstart/precheck.py \
        --rules examples/rapidstart/rules.json --data examples/rapidstart/sample-data
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

# Lima kategori kendala, sama dengan halaman 2.8b di handbook.
CATEGORIES = {
    1: "Mapping & dimensi",
    2: "Tipe & template item",
    3: "Format & panjang data",
    4: "Fixed Asset & depreciation",
    5: "Relasi & urutan upload",
}

EXCEL_ERRORS = {"#N/A", "#REF!", "#VALUE!", "#DIV/0!", "#NAME?", "#NULL!", "#NUM!", "#SPILL!"}
# Cukup ketat untuk menangkap typo umum; bukan validator RFC lengkap.
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(\.[A-Za-z0-9\-]+)+$")
# Angka serial tanggal Excel untuk kira-kira tahun 1954-2119.
EXCEL_SERIAL_RE = re.compile(r"^\d{5}(\.0+)?$")


@dataclass(frozen=True)
class Finding:
    severity: str  # ERROR | WARNING | INFO
    category: int
    file: str
    row: int  # nomor baris seperti di Excel (header = baris 1)
    column: str
    message: str


Table = list[dict[str, str]]


def read_csv(path: Path) -> Table:
    """Baca CSV dan deteksi pemisah ',' atau ';' (Excel locale Indonesia sering memakai ';')."""
    text = path.read_text(encoding="utf-8-sig")
    first_line = text.splitlines()[0] if text else ""
    delimiter = ";" if first_line.count(";") > first_line.count(",") else ","
    reader = csv.DictReader(text.splitlines(), delimiter=delimiter)
    return [{(k or "").strip(): (v if v is not None else "") for k, v in row.items()} for row in reader]


class Checker:
    def __init__(self, rules: dict[str, Any], data_dir: Path) -> None:
        self.rules = rules
        self.data_dir = data_dir
        self.cache: dict[str, Table] = {}
        self.findings: list[Finding] = []

    # ---------- util ----------
    def load(self, name: str) -> Table:
        if name not in self.cache:
            path = self.data_dir / name
            if not path.exists():
                raise FileNotFoundError(f"File tidak ditemukan: {path}")
            self.cache[name] = read_csv(path)
        return self.cache[name]

    def add(self, severity: str, category: int, file: str, row: int, column: str, message: str) -> None:
        self.findings.append(Finding(severity, category, file, row, column, message))

    def lookup_values(self, relation: dict[str, Any]) -> set[str]:
        rows = self.load(relation["file"])
        where: dict[str, str] = relation.get("where", {})
        return {
            r.get(relation["key"], "")
            for r in rows
            if all(r.get(col, "") == val for col, val in where.items())
        }

    # ---------- pemeriksaan ----------
    def run(self) -> list[Finding]:
        self.check_dimension_values()
        for file_name, spec in self.rules["tables"].items():
            self.check_table(file_name, spec)
        return self.findings

    def check_dimension_values(self) -> None:
        """Kategori 1: nilai dimensi yang 'nyasar' ke dimensi lain."""
        file_name = self.rules.get("dimension_values_file")
        if not file_name:
            return
        for idx, row in enumerate(self.load(file_name), start=2):
            dim, code = row.get("Dimension Code", ""), row.get("Code", "")
            allowed = self.rules.get("dimensions", {}).get(dim, {}).get("allowed")
            if allowed is not None and code not in allowed:
                self.add("ERROR", 1, file_name, idx, "Code",
                         f"Nilai '{code}' terdaftar di dimensi {dim}, padahal yang diizinkan: {', '.join(allowed)}. "
                         "Kemungkinan tertukar dengan dimensi lain.")

    def check_table(self, file_name: str, spec: dict[str, Any]) -> None:
        rows = self.load(file_name)
        table_category = spec.get("category", 3)
        key_cols: list[str] = spec.get("key", [])
        seen: dict[tuple[str, ...], int] = {}
        dim_values = self._dimension_index()

        for idx, row in enumerate(rows, start=2):
            if key_cols:
                key = tuple(row.get(c, "").strip() for c in key_cols)
                if key in seen:
                    self.add("ERROR", 3, file_name, idx, "+".join(key_cols),
                             f"Primary key '{' + '.join(key)}' duplikat dengan baris {seen[key]}.")
                else:
                    seen[key] = idx

            for col, cs in spec["columns"].items():
                raw = row.get(col)
                if raw is None:
                    self.add("ERROR", 3, file_name, 1, col, "Kolom tidak ada di file. Cek header hasil export package.")
                    continue
                self.check_cell(file_name, idx, col, raw, cs, table_category, dim_values)

            for lk in spec.get("lookups", []):
                self.check_lookup(file_name, idx, row, lk, table_category)

    def check_cell(self, file_name: str, idx: int, col: str, raw: str, cs: dict[str, Any],
                   table_category: int, dim_values: dict[str, set[str]]) -> None:
        cat = cs.get("category", table_category)
        value = raw.strip()

        if value.upper() in EXCEL_ERRORS:
            self.add("ERROR", 3, file_name, idx, col, f"Nilai error Excel '{value}' ikut terbawa.")
            return
        if not value:
            if cs.get("required"):
                cat_req = 1 if "dimension" in cs else cat
                self.add("ERROR", cat_req, file_name, idx, col, "Kolom wajib masih kosong.")
            return
        if raw != value and cs.get("type") == "code":
            self.add("ERROR", 5, file_name, idx, col,
                     f"Ada spasi di awal/akhir: '{raw}'. Kode ini tidak akan cocok dengan master induk.")

        max_len = cs.get("max_len")
        if max_len and len(value) > max_len:
            self.add("ERROR", 3, file_name, idx, col,
                     f"Panjang {len(value)} karakter, batas field {max_len}. Apply akan gagal (overflow).")

        kind = cs.get("type", "text")
        if kind == "email":
            for part in [p.strip() for p in value.split(";") if p.strip()]:
                if not EMAIL_RE.match(part):
                    self.add("ERROR", 3, file_name, idx, col, f"Format email tidak valid: '{part}'.")
        elif kind == "date":
            self.check_date(file_name, idx, col, value, cat)
        elif kind == "option":
            options: list[str] = cs["options"]
            if value not in options:
                self.add("ERROR", 2 if cat == 3 else cat, file_name, idx, col,
                         f"'{value}' bukan opsi valid. Pilihan: {', '.join(options)}.")
            elif value in cs.get("review_values", []):
                self.add("INFO", 2, file_name, idx, col,
                         f"Bertipe '{value}'. Pastikan tipe ini sesuai skenario transaksi sebelum ada posting.")
        elif kind == "integer" and not re.fullmatch(r"-?\d+", value):
            self.add("ERROR", 3, file_name, idx, col, f"'{value}' bukan bilangan bulat.")

        if "relation" in cs:
            if value not in self.lookup_values(cs["relation"]):
                rel = cs["relation"]
                self.add("ERROR", 5, file_name, idx, col,
                         f"'{value}' tidak ditemukan di {rel['file']} ({rel['key']}). "
                         "Upload/perbaiki master induk dulu.")

        if "dimension" in cs:
            dim = cs["dimension"]
            if value not in dim_values.get(dim, set()):
                self.add("ERROR", 1, file_name, idx, col, f"'{value}' bukan Dimension Value milik dimensi {dim}.")

    def check_date(self, file_name: str, idx: int, col: str, value: str, cat: int) -> None:
        if EXCEL_SERIAL_RE.match(value):
            self.add("ERROR", cat, file_name, idx, col,
                     f"'{value}' terlihat seperti angka serial tanggal Excel, bukan tanggal. "
                     "Format kolom sebagai tanggal sebelum export.")
            return
        for fmt in self.rules.get("date_formats", ["%Y-%m-%d"]):
            try:
                datetime.strptime(value, fmt)
                return
            except ValueError:
                continue
        self.add("ERROR", cat, file_name, idx, col,
                 f"'{value}' tidak cocok dengan format tanggal yang disepakati {self.rules.get('date_formats')}.")

    def check_lookup(self, file_name: str, idx: int, row: dict[str, str], lk: dict[str, Any], cat: int) -> None:
        """Bandingkan nilai kolom dengan nilai hasil 'jalan' lewat beberapa tabel (mis. FA -> Subclass -> default PG)."""
        actual = row.get(lk["column"], "").strip()
        value = row.get(lk["start"], "").strip()
        for hop in lk["path"]:
            match = next((r for r in self.load(hop["file"]) if r.get(hop["key"], "").strip() == value), None)
            if match is None:
                return  # relasi putus sudah dilaporkan oleh pemeriksaan relasi
            value = match.get(hop["take"], "").strip()
        if actual and value and actual != value:
            self.add(lk.get("severity", "WARNING"), lk.get("category", cat), file_name, idx, lk["column"],
                     f"'{actual}' berbeda dari nilai yang diharapkan '{value}'. {lk.get('message', '')}".strip())

    def _dimension_index(self) -> dict[str, set[str]]:
        file_name = self.rules.get("dimension_values_file")
        index: dict[str, set[str]] = defaultdict(set)
        if file_name:
            for row in self.load(file_name):
                index[row.get("Dimension Code", "")].add(row.get("Code", ""))
        return index


def upload_order(rules: dict[str, Any]) -> list[str]:
    """Urutan upload induk -> anak dari relasi antar file data (topological sort).

    Raise ValueError jika ada relasi melingkar.
    """
    tables = rules["tables"]
    deps: dict[str, set[str]] = {name: set() for name in tables}
    for name, spec in tables.items():
        for cs in spec["columns"].values():
            parent = cs.get("relation", {}).get("file")
            if parent in tables and parent != name:
                deps[name].add(parent)
        for lk in spec.get("lookups", []):
            for hop in lk["path"]:
                if hop["file"] in tables and hop["file"] != name:
                    deps[name].add(hop["file"])

    order: list[str] = []
    state: dict[str, int] = {}  # 1 = sedang dikunjungi, 2 = selesai

    def visit(node: str, trail: list[str]) -> None:
        if state.get(node) == 2:
            return
        if state.get(node) == 1:
            raise ValueError("Relasi melingkar: " + " -> ".join(trail + [node]))
        state[node] = 1
        for parent in sorted(deps[node]):
            visit(parent, trail + [node])
        state[node] = 2
        order.append(node)

    for node in sorted(tables, key=lambda n: tables[n].get("layer", 99)):
        visit(node, [])
    return order


def print_report(findings: list[Finding], order: list[str], rules: dict[str, Any]) -> None:
    print("Urutan upload yang disarankan (induk -> anak):")
    for i, name in enumerate(order, start=1):
        print(f"  {i}. {name}  [{rules['tables'][name].get('table', '')}]")
    print()

    by_cat: dict[int, list[Finding]] = defaultdict(list)
    for f in findings:
        by_cat[f.category].append(f)
    for cat in sorted(CATEGORIES):
        items = by_cat.get(cat, [])
        print(f"== Kategori {cat}: {CATEGORIES[cat]} ({len(items)} temuan)")
        for f in sorted(items, key=lambda x: (x.file, x.row, x.column)):
            print(f"  [{f.severity}] {f.file} baris {f.row}, kolom '{f.column}': {f.message}")
    errors = sum(f.severity == "ERROR" for f in findings)
    warnings = sum(f.severity == "WARNING" for f in findings)
    print(f"\nRingkasan: {errors} ERROR, {warnings} WARNING, {len(findings) - errors - warnings} INFO.")
    if errors:
        print("Perbaiki semua ERROR di file sumber sebelum Import ke Configuration Package.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pre-check CSV master data sebelum RapidStart.")
    parser.add_argument("--rules", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    args = parser.parse_args(argv)

    rules = json.loads(args.rules.read_text(encoding="utf-8"))
    try:
        order = upload_order(rules)
        findings = Checker(rules, args.data).run()
    except (FileNotFoundError, ValueError) as exc:
        print(f"Gagal: {exc}", file=sys.stderr)
        return 2
    print_report(findings, order, rules)
    return 1 if any(f.severity == "ERROR" for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
