# Sales Invoice Tool

## Overview
Sales Invoice Tool is a Tkinter-based desktop utility that provides two main features:
1. **Word to PDF Conversion** — Converts all `.doc` and `.docx` files in a selected folder to PDF using Microsoft Word (Windows only).
2. **Invoice Extractor (PDF to CSV)** — Extracts key fields from PDF invoices (Invoice No., Date, Total Amount, Amount in Words) into a CSV file.

---

## Features
- Simple GUI with two main buttons for each task.
- Batch processing for multiple files.
- Message box feedback for warnings, errors, and success states.

---

## Usage

1. Run the app:
```bash
dist/main.exe
```
2. **Word to Pdf:**
   - Select folder with Word files.
   - Select destination folder for PDFs.
3. **Invoice Extractor:**
   - Select folder containing PDF invoices.
   - Extracted data is saved into `Sales invoice data.csv`.


---

## Known Issues
- Word to PDF requires Microsoft Word installed and accessible via COM.
- PDF extraction works only for PDFs with same pattern invoices which we have kept in test folder (not scanned images).
- For scanned invoices, OCR integration would be required.

---

![Home window snap](image.png)