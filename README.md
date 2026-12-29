# Supplier Document Extraction

## Task Overview
Our chemical distribution business receives Safety Data Sheets (SDS) and Technical Data Sheets (TDS) from many suppliers, and today someone keys the key facts from each one into the product master by hand. The documents come from different companies, in different layouts and in English, German, Spanish and French, and some arrive in a state no script can read. We want a repeatable Python extractor that turns a folder of these PDFs into one clean spreadsheet our data team can load and trust. A field left blank is far cheaper for us to fix than a field filled in wrongly.

## Objectives
- Produce one row per PDF in `documents/`, including files that cannot be read, with a short note on how each file was handled.
- Capture, for every document where the text supports it: document type (SDS or TDS), product, supplier, CAS numbers, issue date (YYYY-MM-DD) and shelf life (whole months).
- Work from the patterns in the documents, not from knowledge of specific files: the same script must give sensible results on supplier documents it has never seen.
- Prefer a blank over a guess whenever a value is missing, ambiguous or cannot be read reliably.

## What you have
- `documents/` — 15 supplier PDFs (all companies and products are fictitious). Not every file in the folder is an SDS or a TDS.
- `extract.py` — a starter that already lists the PDFs and writes the spreadsheet in the expected shape; the extraction itself is yours to write.
- `requirements.txt` — `pdfplumber`, `pypdf` and `openpyxl` are available.

## Output contract
`python extract.py [DOCUMENTS_DIR] [OUTPUT_XLSX]` (defaults: `documents/` and `documents_extracted.xlsx`) writes a single sheet with these columns:

| Column | Format |
|---|---|
| `file_name` | the PDF's file name |
| `doc_type` | `SDS` or `TDS`; blank for any other kind of document |
| `product` | product name as the document states it (the trade name, where one is given) |
| `supplier` | the company that issued the document (not a distributor, sales agent or emergency-contact service) |
| `cas_numbers` | CAS numbers in `NNNNNNN-NN-N` form, separated by `; ` |
| `issue_date` | `YYYY-MM-DD`: the date of the current issue or revision |
| `shelf_life_months` | whole number of months, when the document states a single shelf life |
| `extraction_status` | free text: how the file was handled |

## How to run
```bash
./run.sh            # installs requirements, then runs extract.py on documents/
```

## How to Verify
- Run `./run.sh` and open `documents_extracted.xlsx`: there is exactly one row per PDF in `documents/`, including the files that could not be read.
- Spot-check a few rows against the PDFs themselves: every value you filled in should be one you can point to in the document.
- Copy a couple of the PDFs into a new folder and run `python extract.py <folder> out.xlsx` to confirm the script does not depend on the file names it was written against.

## How you will be assessed
- Accuracy of each field across the documents, where a wrong value counts against you more than a blank.
- Whether the extractor keeps working on unseen documents and on files that will not extract cleanly.
- Clarity of the approach: readable code and short notes on the decisions you made.
