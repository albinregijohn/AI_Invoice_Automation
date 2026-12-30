
from src.validator import validate_invoice


def test_valid_invoice():

    invoice_data = {
        "Invoice Number": "INV-001",
        "Invoice Date": "15-12-2026",
        "Supplier": "ABC Technologies",
        "Customer": "John Enterprises",
        "Total Amount": 11800.00
    }

    errors = validate_invoice(invoice_data)

    assert errors == []


def test_missing_invoice_number():

    invoice_data = {
        "Invoice Number": None,
        "Invoice Date": "15-12-2026",
        "Supplier": "ABC Technologies",
        "Customer": "John Enterprises",
        "Total Amount": 11800.00
    }

    errors = validate_invoice(invoice_data)

    assert "Invoice Number is missing" in errors


def test_invalid_invoice_date():

    invoice_data = {
        "Invoice Number": "INV-002",
        "Invoice Date": "45-15-2026",
        "Supplier": "ABC Technologies",
        "Customer": "John Enterprises",
        "Total Amount": 11800.00
    }

    errors = validate_invoice(invoice_data)

    assert "Invalid invoice date format" in errors


def test_zero_invoice_amount():

    invoice_data = {
        "Invoice Number": "INV-003",
        "Invoice Date": "15-12-2026",
        "Supplier": "ABC Technologies",
        "Customer": "John Enterprises",
        "Total Amount": 0
    }

    errors = validate_invoice(invoice_data)

    assert "Total amount must be greater than zero" in errors
