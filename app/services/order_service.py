orders = {
"ORD-1001": "Shipped – arriving tomorrow",
"ORD-1002": "Processing in warehouse"
}

def lookup_order(message):

    for order in orders:
        if order in message:
            return f"Order {order}: {orders[order]}"

    return "I could not find that order."