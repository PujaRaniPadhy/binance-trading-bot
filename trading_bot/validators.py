def validate_side(side):
    if side not in ["BUY", "SELL"]:
        print("Invalid side. Use BUY or SELL.")
        return False
    return True


def validate_order_type(order_type):
    if order_type not in ["MARKET", "LIMIT"]:
        print("Invalid type. Use MARKET or LIMIT.")
        return False
    return True


def validate_quantity(qty):
    if qty <= 0:
        print("Quantity must be positive.")
        return False
    return True


def validate_price(price, order_type):
    if order_type == "LIMIT" and price <= 0:
        print("Price required for LIMIT order.")
        return False
    return True