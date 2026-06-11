import argparse

from bot.client import get_client
from bot.orders import OrderManager
from bot.logging_config import setup_logger
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

def main():

    try:

        parser = argparse.ArgumentParser(
            description="Binance Futures Testnet Trading Bot"
        )

        parser.add_argument("--symbol", required=True)
        parser.add_argument("--side", required=True)
        parser.add_argument("--type", required=True)
        parser.add_argument("--quantity", required=True)
        parser.add_argument("--price")

        args = parser.parse_args()

        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        client = get_client()
        logger = setup_logger()

        manager = OrderManager(
            client,
            logger
        )

        print("\n===== ORDER REQUEST =====")
        print("Symbol:", symbol)
        print("Side:", side)
        print("Type:", order_type)
        print("Quantity:", quantity)

        if order_type == "MARKET":

            response = manager.place_market_order(
                symbol,
                side,
                quantity
            )

        else:

            if args.price is None:
                raise ValueError(
                    "Price required for LIMIT order"
                )

            price = validate_price(
                args.price
            )

            print("Price:", price)

            response = manager.place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        print("\n===== ORDER RESPONSE =====")
        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))

        print("\nSUCCESS")

    except Exception as e:

        print("\nFAILED")
        print(str(e))


if __name__ == "__main__":
    main()