# AI Invoice Automation System

A Python-based invoice processing application that extracts information from PDF invoices, validates invoice data, detects duplicate invoice numbers, and generates professionally formatted Excel reports.

> **Current version:** 1.0  
> **Project type:** Python Automation  
> **Status:** Working prototype

## 1. Project Overview

Manually processing multiple invoices can be time-consuming and prone to errors.

This application automates the initial invoice-processing workflow by reading PDF invoices, extracting important information, validating the extracted data, and consolidating the results into an Excel report.

The current implementation uses rule-based text extraction and regular expressions. AI-based extraction and OCR are possible future enhancements, not features of the current version.

## 2. Features

- **Bulk PDF Processing:** Processes multiple PDF invoices from an input folder.
- **PDF Text Extraction:** Extracts text using PyMuPDF.
- **Invoice Data Extraction:** Identifies invoice number, date, supplier, customer and total amount.
- **Multiple Label Support:** Recognises common variations such as Invoice No., Vendor, Bill To and Grand Total.
- **Data Validation:** Checks required fields, date formats and invoice amounts.
- **Duplicate Detection:** Identifies repeated invoice numbers.
- **Excel Report Generation:** Consolidates invoice information into a formatted Excel workbook.
- **Logging:** Records processing events, validation warnings and errors.
- **Automated Testing:** Uses pytest to test individual application modules.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| PyMuPDF | PDF text extraction |
| Regular Expressions | Invoice field extraction |
| Pandas | Data processing |
| OpenPyXL | Excel report formatting |
| Pytest | Automated testing |
| VS Code | Development environment |
| Git & GitHub | Version control |

## 4. Project Structure

```text
AI_Invoice_Automation/
│
├── invoices/
│   └── input/
│
├── output/
│   └── invoice_report.xlsx
│
├── logs/
│   └── invoice_processing.log
│
├── src/
│   ├── __init__.py
│   ├── pdf_reader.py
│   ├── extractor.py
│   ├── validator.py
│   ├── report_generator.py
│   └── logger_config.py
│
├── tests/
│   ├── test_extractor.py
│   ├── test_validator.py
│   ├── test_pdf_reader.py
│   └── test_report_generator.py
│
├── main.py
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_Invoice_Automation
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
venv\Scripts\activate.bat
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 6. How to Run

### Step 1: Add PDF invoices

Place your PDF invoices inside:

```text
invoices/input/
```

### Step 2: Execute the application

```bash
python main.py
```

### Step 3: Access the generated report

The application generates:

```text
output/invoice_report.xlsx
```

### Step 4: Check processing logs

Processing information is recorded in:

```text
logs/invoice_processing.log
```

## 7. Processing Workflow

```text
       PDF Invoice Files
               |
               v
        PDF Text Extraction
               |
               v
       Invoice Field Extraction
               |
               v
         Data Validation
               |
               v
       Duplicate Detection
               |
               v
       Excel Report Generation
               |
               v
        Processing Summary
```

## 8. Extracted Invoice Information

The application currently extracts:

| Field | Description |
|---|---|
| Invoice Number | Unique invoice identifier |
| Invoice Date | Date of invoice |
| Supplier | Supplier or vendor name |
| Customer | Customer name |
| Total Amount | Invoice total |
| Validation Status | Valid or Invalid |
| Validation Errors | Identified validation issues |

## 9. Automated Testing

The project uses pytest to verify individual modules.

Run all tests:

```bash
python -m pytest -v
```

Current test coverage includes:

- Invoice number extraction
- Supplier extraction
- Total amount extraction
- Valid invoice validation
- Missing invoice number detection
- Invalid date detection
- Zero amount detection
- PDF reading
- Excel report generation

**Current test result: 9 tests passed.**

## 10. Current Limitations

- Supports text-based PDFs; scanned documents require OCR.
- Extraction depends on supported invoice labels and text layouts.
- Complex invoice tables and unusual amount formats may require additional extraction rules.
- Date validation currently supports three specified formats.
- Duplicate detection currently checks repeated invoice numbers, not every possible form of duplicate document.
- The application does not independently verify invoice authenticity or tax compliance.

## 11. Future Enhancements

Planned improvements include:

- OCR support for scanned invoices.
- AI-assisted extraction for complex invoice layouts.
- Support for additional invoice formats and currencies.
- Improved financial and tax-field validation.
- More comprehensive duplicate detection.
- Dashboard for invoice processing statistics.
- Enhanced reporting and error management.

## 12. Author

Developed as an independent Python automation and portfolio project.

**Focus areas:** Python Programming, Process Automation, PDF Processing, Data Extraction and Excel Reporting.