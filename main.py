
from pathlib import Path

from src.pdf_reader import read_pdf
from src.extractor import extract_invoice_data
from src.validator import validate_invoice
from src.report_generator import generate_excel_report
from src.logger_config import logger


# ==========================================
# 1. DEFINE FOLDER LOCATIONS
# ==========================================

input_folder = Path("invoices/input")
output_path = Path("output/invoice_report.xlsx")


# ==========================================
# 2. PROCESS ONE INVOICE
# ==========================================

def process_invoice(pdf_path):

    print(f"\nProcessing: {pdf_path.name}")

    logger.info(f"Processing invoice file: {pdf_path.name}")

    # Read PDF
    invoice_text = read_pdf(pdf_path)

    if invoice_text is None:

        logger.error(f"Unable to read PDF: {pdf_path.name}")

        return {
            "File Name": pdf_path.name,
            "Invoice Number": None,
            "Invoice Date": None,
            "Supplier": None,
            "Customer": None,
            "Total Amount": None,
            "Validation Status": "Invalid",
            "Validation Errors": "Unable to read PDF"
        }

    # Extract invoice information
    invoice_data = extract_invoice_data(invoice_text)

    invoice_data["File Name"] = pdf_path.name

    # Validate invoice information
    errors = validate_invoice(invoice_data)

    # Add validation status
    invoice_data["Validation Status"] = (
        "Invalid" if errors else "Valid"
    )

    invoice_data["Validation Errors"] = "; ".join(errors)

    # Log validation results
    if errors:

        logger.warning(
            f"Validation errors in {pdf_path.name}: {errors}"
        )

    else:

        logger.info(
            f"Invoice successfully validated: {pdf_path.name}"
        )

    return invoice_data


# ==========================================
# 3. PROCESS ALL INVOICES
# ==========================================

def main():

    logger.info("Invoice automation process started")

    invoice_records = []

    pdf_files = sorted(input_folder.glob("*.pdf"))

    if not pdf_files:

        print("No PDF invoices found.")

        logger.warning("No PDF invoices found in input folder")

        return

    logger.info(f"Found {len(pdf_files)} PDF invoices")

    for pdf_file in pdf_files:

        invoice_data = process_invoice(pdf_file)

        invoice_records.append(invoice_data)


    # ======================================
    # 4. DETECT DUPLICATE INVOICE NUMBERS
    # ======================================

    invoice_numbers = set()

    for record in invoice_records:

        number = record["Invoice Number"]

        if number:

            if number in invoice_numbers:

                record["Validation Status"] = "Invalid"

                existing_errors = record["Validation Errors"]

                duplicate_error = "Duplicate invoice number"

                record["Validation Errors"] = (
                    existing_errors + "; " + duplicate_error
                    if existing_errors else duplicate_error
                )

                logger.warning(
                    f"Duplicate invoice number detected: {number}"
                )

            else:

                invoice_numbers.add(number)


    # ======================================
    # 5. GENERATE EXCEL REPORT
    # ======================================

    generate_excel_report(
        invoice_records,
        output_path
    )

    logger.info("Excel invoice report generated successfully")


    # ======================================
    # 6. DISPLAY PROCESSING SUMMARY
    # ======================================

    valid_count = sum(
        record["Validation Status"] == "Valid"
        for record in invoice_records
    )

    invalid_count = len(invoice_records) - valid_count

    print("\n====================================")
    print("       PROCESSING SUMMARY")
    print("====================================")

    print("Total invoices:", len(invoice_records))
    print("Valid invoices:", valid_count)
    print("Invalid invoices:", invalid_count)

    print("====================================")

    logger.info(
        f"Processing completed. Total: {len(invoice_records)}, "
        f"Valid: {valid_count}, Invalid: {invalid_count}"
    )


# ==========================================
# 7. START PROGRAM
# ==========================================

if __name__ == "__main__":

    main()
