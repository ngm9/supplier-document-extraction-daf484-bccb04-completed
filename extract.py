"""Extract key fields from the SDS/TDS PDFs in documents/ into an Excel file.

Usage:
    python extract.py [DOCUMENTS_DIR] [OUTPUT_XLSX]

Defaults: documents/ and documents_extracted.xlsx next to this script.

Output: one sheet, one row per PDF, with exactly these columns:
    file_name, doc_type, product, supplier, cas_numbers,
    issue_date, shelf_life_months, extraction_status
"""
from __future__ import annotations

import sys
from pathlib import Path

import pdfplumber  # noqa: F401  (available; use it or pypdf)
from openpyxl import Workbook

COLUMNS = ["file_name", "doc_type", "product", "supplier", "cas_numbers",
           "issue_date", "shelf_life_months", "extraction_status"]


def extract(path: Path) -> dict:
    """Return one output row for a single PDF."""
    row = dict.fromkeys(COLUMNS)
    row["file_name"] = path.name
    # TODO: read the document and fill in the other fields.
    return row


def main(argv: list[str]) -> int:
    here = Path(__file__).resolve().parent
    docs = Path(argv[1]) if len(argv) > 1 else here / "documents"
    out = Path(argv[2]) if len(argv) > 2 else here / "documents_extracted.xlsx"

    wb = Workbook()
    ws = wb.active
    ws.title = "documents"
    ws.append(COLUMNS)
    for pdf in sorted(docs.glob("*.pdf"), key=lambda p: p.name.lower()):
        row = extract(pdf)
        ws.append([row[c] for c in COLUMNS])
    wb.save(out)
    print(f"wrote {ws.max_row - 1} rows to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
