
from src.extractor import extract_invoice_data


def test_extract_invoice_number():

    invoice_text = """
    Invoice Number: INV-2026-001
    Invoice Date: 15-12-2026
    Supplier: ABC Technologies
    Customer: John Enterprises
    Total: 11800
    """

    result = extract_invoice_data(invoice_text)

    assert result["Invoice Number"] == "INV-2026-001"


def test_extract_supplier():

    invoice_text = """
    Vendor: ABC Technologies
    """

    result = extract_invoice_data(invoice_text)

    assert result["Supplier"] == "ABC Technologies"


def test_extract_total_amount():

    invoice_text = """
    Grand Total: ₹15,500.00
    """

    result = extract_invoice_data(invoice_text)

    assert result["Total Amount"] == 15500.00
