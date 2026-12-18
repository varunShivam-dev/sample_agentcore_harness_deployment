import pytest

from lambdas.process_refund.handler import lambda_handler


def test_valid_refund():
    result = lambda_handler(
        {"order_id": "ORD-5521", "amount": 79.99},
        None
    )

    assert "Refund of $79.99 processed" in result
    assert "ORD-5521" in result


def test_missing_order_id():
    result = lambda_handler({"amount": 79.99}, None)

    assert result == "Order ID is required"


def test_missing_amount():
    result = lambda_handler({"order_id": "ORD-5521"}, None)

    assert result == "Refund amount is required"


@pytest.mark.parametrize(
    "amount",
    [0, -10, True, "invalid", float("nan"), float("inf")]
)
def test_invalid_refund_amount(amount):
    result = lambda_handler(
        {"order_id": "ORD-5521", "amount": amount},
        None
    )

    assert result in [
        "Invalid refund amount",
        "Refund amount must be greater than zero and finite"
    ]