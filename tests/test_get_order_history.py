from lambdas.get_order_history.handler import lambda_handler


def test_customer_order_history():
    result = lambda_handler({"customer_id": "C-1001"}, None)

    assert "ORD-5521" in result
    assert "ORD-5488" in result
    assert "Wireless Headphones" in result
    assert "USB-C Hub" in result


def test_second_customer_order():
    result = lambda_handler({"customer_id": "C-1002"}, None)

    assert "ORD-5390" in result
    assert "Mechanical Keyboard" in result


def test_unknown_customer():
    result = lambda_handler({"customer_id": "C-9999"}, None)

    assert result == "No orders found for customer C-9999"


def test_missing_customer_id():
    result = lambda_handler({}, None)

    assert result == "Customer ID is required"