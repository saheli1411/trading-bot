import argparse
import os
import logging

from bot.logging_config import setup_logging
from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)

def main():
    setup_logging()
    logger = logging.getLogger("cli")

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True, dest="order_type")
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.order_type)
        validate_quantity(args.quantity)
        validate_price(args.price, args.order_type)

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise RuntimeError("API credentials not set in environment variables")

        client = BinanceFuturesClient(api_key, api_secret)

        logger.info(
            f"Placing order: {args.symbol} {args.side} {args.order_type} qty={args.quantity} price={args.price}"
        )

        response = place_order(
            client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )

        print("\nOrder Request Summary")
        print("---------------------")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.order_type}")
        print(f"Quantity: {args.quantity}")
        if args.price:
            print(f"Price: {args.price}")

        print("\nOrder Response")
        print("--------------")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice')}")

        print("\n✅ Order placed successfully")

    except Exception as e:
        logger.exception("Order failed")
        print(f"\n❌ Order failed: {e}")

if __name__ == "__main__":
    main()
