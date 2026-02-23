
from orders import place_market_order, place_limit_order
from validators import *
from logging_config import logger

symbol = input("Enter symbol (e.g., BTCUSDT): ").upper()
side = input("Enter side (BUY/SELL): ").upper()
order_type = input("Enter type (MARKET/LIMIT): ").upper()
quantity = float(input("Enter quantity: "))

price = 0
if order_type == "LIMIT":
    price = float(input("Enter price: "))


# Validate inputs
if not validate_side(side): exit()
if not validate_order_type(order_type): exit()
if not validate_quantity(quantity): exit()
if not validate_price(price, order_type): exit()


try:
    if order_type == "MARKET":
        result = place_market_order(symbol, side, quantity)
    else:
        result = place_limit_order(symbol, side, quantity, price)

    print("Order placed successfully!")
    print(result)

    logger.info(f"Order success: {result}")

except Exception as e:
    print("Error placing order:", e)
    logger.error(f"Order failed: {e}")