
from datetime import datetime
from src.logger_config import logger


def validate_invoice(invoice_data):

    errors = []

    required_fields = [
        "Invoice Number",
        "Invoice Date",
        "Supplier",
        "Total Amount"
    ]

    for field in required_fields:

        if not invoice_data[field]:
            errors.append(f"{field} is missing")

    invoice_date = invoice_data["Invoice Date"]

    if invoice_date:

        valid_date = False

        date_formats = [
            "%d-%m-%Y",
            "%d/%m/%Y",
            "%Y-%m-%d"
        ]

        for date_format in date_formats:

            try:
                datetime.strptime(invoice_date, date_format)
                valid_date = True
                break

            except ValueError:
                continue

        if not valid_date:
            errors.append("Invalid invoice date format")

    amount = invoice_data["Total Amount"]

    if amount is not None:

        if amount <= 0:
            errors.append("Total amount must be greater than zero")

    if errors:

        logger.warning(
            f"Invoice validation failed: {errors}"
        )

    else:

        logger.info(
            f"Invoice validation successful: {invoice_data['Invoice Number']}"
        )

    return errors
