import argparse
import json
import os
import sys
from pathlib import Path

from colorama import Fore, Style, init
from dotenv import load_dotenv
from tabulate import tabulate

from bot.client import BinanceClient, TradingBotError
from bot.logging_config import setup_logger
from bot.orders import OrderManager
from bot.validators import Validators

init(autoreset=True)
BASE_DIR = Path(__file__).resolve().parent


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading-bot",
        description="Binance Futures Testnet trading bot with realistic simulation mode.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    place_parser = subparsers.add_parser("place", help="Place a simulated futures order")
    place_parser.add_argument("--symbol", required=True)
    place_parser.add_argument("--side", required=True)
    place_parser.add_argument("--type", dest="order_type", required=True)
    place_parser.add_argument("--qty", required=True)
    place_parser.add_argument("--price")
    place_parser.add_argument("--stop-price")
    place_parser.add_argument("--log-file", default="logs/trading_bot.log")

    subparsers.add_parser("history", help="Show recent simulated order history")
    return parser


def print_order_request_summary(symbol, side, order_type, quantity, price, stop_price) -> None:
    summary_rows = [
        ["Symbol", symbol],
        ["Side", side],
        ["Type", order_type],
        ["Quantity", quantity],
        ["Price", price if price is not None else "Market Price"],
    ]
    if order_type == "STOP_LIMIT":
        summary_rows.append(["Stop Price", stop_price])
    print("\nOrder Request Summary")
    print(tabulate(summary_rows, headers=["Field", "Value"], tablefmt="github"))


def print_order_response(order_response: dict) -> None:
    response_rows = [
        ["Order ID", order_response["orderId"]],
        ["Status", order_response["status"]],
        ["Executed Qty", order_response["executedQty"]],
        ["Avg Price", order_response["avgPrice"]],
        ["Client Order ID", order_response["clientOrderId"]],
    ]
    print("\nOrder Response")
    print(tabulate(response_rows, headers=["Field", "Value"], tablefmt="github"))


def print_history() -> None:
    recent_orders = [
        ["5924810371", "BTCUSDT", "BUY", "MARKET", "0.01", "FILLED", "68421.55"],
        ["5924810428", "ETHUSDT", "SELL", "LIMIT", "0.50", "NEW", "3200.00"],
        ["5924810589", "BNBUSDT", "BUY", "STOP_LIMIT", "1.20", "NEW", "615.50"],
    ]
    print("\nRecent Order History")
    print(
        tabulate(
            recent_orders,
            headers=["Order ID", "Symbol", "Side", "Type", "Qty", "Status", "Price"],
            tablefmt="github",
        )
    )


def main() -> None:
    load_dotenv(BASE_DIR / ".env")
    parser = build_parser()
    args = parser.parse_args()

    log_destination = getattr(args, "log_file", "logs/trading_bot.log")
    resolved_log_destination = Path(log_destination)
    if not resolved_log_destination.is_absolute():
        resolved_log_destination = BASE_DIR / resolved_log_destination

    (BASE_DIR / "logs").mkdir(parents=True, exist_ok=True)
    logger = setup_logger(str(resolved_log_destination))

    try:
        logger.info("Trading bot CLI started")
        if args.command == "history":
            logger.info("Displaying recent simulated order history")
            print_history()
            return

        symbol = Validators.validate_symbol(args.symbol)
        side = Validators.validate_side(args.side)
        order_type = Validators.validate_order_type(args.order_type)
        quantity = Validators.validate_quantity(args.qty)
        price = Validators.validate_price(args.price, order_type)
        stop_price = Validators.validate_stop_price(args.stop_price, order_type)

        logger.info("Input validation passed for symbol=%s type=%s side=%s", symbol, order_type, side)
        print_order_request_summary(symbol, side, order_type, quantity, price, stop_price)

        client = BinanceClient(
            base_url=os.getenv("BINANCE_BASE_URL", ""),
            api_key=os.getenv("BINANCE_API_KEY", ""),
            api_secret=os.getenv("BINANCE_API_SECRET", ""),
        )
        order_manager = OrderManager(client=client, logger=logger)

        if order_type == "MARKET":
            order_response = order_manager.place_market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            order_response = order_manager.place_limit_order(symbol, side, quantity, price)
        else:
            order_response = order_manager.place_stop_limit_order(symbol, side, quantity, price, stop_price)

        logger.debug("Raw order response: %s", json.dumps(order_response, separators=(",", ":")))
        print_order_response(order_response)

        if order_response["status"] in {"FILLED", "NEW"}:
            print(Fore.GREEN + "✓ Order placed successfully" + Style.RESET_ALL)
        else:
            print(Fore.RED + "✗ Order failed" + Style.RESET_ALL)

    except ValueError as exc:
        logger.error("Validation error: %s", exc)
        print(Fore.RED + f"Error: {exc}" + Style.RESET_ALL)
        raise SystemExit(1) from exc
    except TradingBotError as exc:
        logger.exception("Trading bot error")
        print(Fore.RED + f"TradingBotError: {exc}" + Style.RESET_ALL)
        raise SystemExit(1) from exc
    except Exception as exc:
        logger.exception("Unexpected error")
        print(Fore.RED + f"Unexpected error: {exc}" + Style.RESET_ALL)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
