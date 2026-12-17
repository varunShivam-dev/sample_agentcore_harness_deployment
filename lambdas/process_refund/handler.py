import math


def lambda_handler(event, context):

    order_id = event.get("order_id")
    amount = event.get("amount")

    if not order_id:
        return "Order ID is required"

    if amount is None:
        return "Refund amount is required"

    if isinstance(amount, bool):
        return "Invalid refund amount"

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return "Invalid refund amount"

    if not math.isfinite(amount) or amount <= 0:
        return "Refund amount must be greater than zero and finite"

    return (
        f"Refund of ${amount:.2f} processed "
        f"for order {order_id}. "
        f"Expect 3-5 business days."
    )