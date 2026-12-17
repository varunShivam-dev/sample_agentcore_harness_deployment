ORDERS = {
    "C-1001": [
        {
            "order_id": "ORD-5521",
            "item": "Wireless Headphones",
            "amount": 79.99,
            "status": "Delivered",
            "order_date": "2025-04-20",
            "delivered_date": "2025-04-28",
            "tracking": "TRK-998877",
        },
        {
            "order_id": "ORD-5488",
            "item": "USB-C Hub",
            "amount": 45.00,
            "status": "Shipped",
            "order_date": "2025-05-01",
            "estimated_delivery": "2025-05-06",
            "tracking": "TRK-887766",
        },
    ],
    "C-1002": [
        {
            "order_id": "ORD-5390",
            "item": "Mechanical Keyboard",
            "amount": 149.99,
            "status": "Delayed",
            "order_date": "2025-04-15",
            "estimated_delivery": "2025-04-25",
            "tracking": "TRK-776655",
        },
    ],
}


def lambda_handler(event, context):

    customer_id = event.get("customer_id")

    if not customer_id:
        return "Customer ID is required"

    orders = ORDERS.get(customer_id)

    if not orders:
        return f"No orders found for customer {customer_id}"

    lines = []

    for order in orders:

        line = (
            f"Order {order['order_id']}: "
            f"{order['item']} — ${order['amount']:.2f} "
            f"[{order['status']}] "
            f"Ordered: {order['order_date']} "
        )

        if order.get("delivered_date"):
            line += f"Delivered: {order['delivered_date']} "

        if order.get("estimated_delivery"):
            line += f"Est. Delivery: {order['estimated_delivery']} "

        line += f"Tracking: {order['tracking']}"

        lines.append(line)

    return "\n".join(lines)