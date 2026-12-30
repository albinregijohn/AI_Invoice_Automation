
import re
from src.logger_config import logger


def extract_field(pattern, text):

    match = re.search(
        pattern,
        text,
        re.IGNORECASE | re.MULTILINE
    )

    if match:
        return match.group(1).strip()

    return None


def extract_invoice_data(invoice_text):

    invoice_number = extract_field(
        r"(?:Invoice Number|Invoice No\.?|Invoice #|Bill Number)\s*[:#]?\s*(.+)",
        invoice_text
    )

    invoice_date = extract_field(
        r"(?:Invoice Date|Date)\s*:\s*(.+)",
        invoice_text
    )

    supplier = extract_field(
        r"(?:Supplier|Vendor|Billed By)\s*:\s*(.+)",
        invoice_text
    )

    customer = extract_field(
        r"(?:Customer|Bill To|Billed To)\s*:\s*(.+)",
        invoice_text
    )

    total_amount = extract_field(
        r"(?:Grand Total|Total Amount|Amount Due|Total)"
        r"\s*[:\n]*\s*₹?\s*([\d,]+(?:\.\d{2})?)",
        invoice_text
    )

    amount_value = None

    if total_amount:

        try:
            amount_value = float(
                total_amount.replace(",", "")
            )

        except ValueError:
            logger.warning("Could not convert invoice amount to number")

    invoice_data = {
        "Invoice Number": invoice_number,
        "Invoice Date": invoice_date,
        "Supplier": supplier,
        "Customer": customer,
        "Total Amount": amount_value
    }

    logger.info(
        f"Invoice extraction completed: {invoice_number or 'Invoice number not found'}"
    )

    return invoice_data
