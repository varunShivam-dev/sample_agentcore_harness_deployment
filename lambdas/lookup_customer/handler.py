CUSTOMERS = {
    "C-1001": {
        "name": "Sarah Johnson",
        "email": "sarah.johnson@email.com",
        "phone": "555-0142",
        "account_status": "active",
    },
    "C-1002": {
        "name": "Mike Chen",
        "email": "mike.chen@email.com",
        "phone": "555-0198",
        "account_status": "active",
    },
}


def lambda_handler(event, context):

    customer_id = event.get("customer_id")

    if not customer_id:
        return "Customer ID is required"

    customer = CUSTOMERS.get(customer_id)

    if not customer:
        return f"No customer found with ID {customer_id}"

    return (
        f"Customer: {customer['name']}\n"
        f"Email: {customer['email']}\n"
        f"Phone: {customer['phone']}\n"
        f"Account Status: {customer['account_status']}"
    )