from lambdas.lookup_customer.handler import lambda_handler


def test_valid_customer():
    result = lambda_handler({"customer_id": "C-1001"}, None)

    assert "Sarah Johnson" in result
    assert "sarah.johnson@email.com" in result
    assert "active" in result


def test_unknown_customer():
    result = lambda_handler({"customer_id": "C-9999"}, None)

    assert result == "No customer found with ID C-9999"


def test_missing_customer_id():
    result = lambda_handler({}, None)

    assert result == "Customer ID is required"