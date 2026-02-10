from numbers import Real


def calculate_average_order_value(orders):
    total = 0.0
    count = 0

    for order in orders:
        if not isinstance(order, dict):
            continue
        if order.get("status") == "cancelled":
            continue
        amount = order.get("amount")
        if isinstance(amount, bool) or not isinstance(amount, Real):
            continue
        total += float(amount)
        count += 1

    if count == 0:
        return 0.0
    return total / count
