import random
import string
import time
import logging


class TradingBotError(Exception):
    pass


class BinanceClient:
    def __init__(self, base_url: str = "", api_key: str = "", api_secret: str = "") -> None:
        self.base_url = base_url
        self.api_key = api_key
        self.api_secret = api_secret

    def _mock_response(self, symbol, side, order_type, quantity, price, stop_price):
        order_id = random.randint(1000000000, 9999999999)
        client_order_id = "".join(random.choices(string.ascii_letters + string.digits, k=16))
        event_time = int(time.time() * 1000)

        reference_price = float(price) if price is not None else round(random.uniform(25000, 75000), 2)
        average_price = reference_price if order_type == "MARKET" else 0
        executed_quantity = quantity if order_type == "MARKET" else 0
        order_status = "FILLED" if order_type == "MARKET" else "NEW"
        time_in_force = {"MARKET": "IOC", "LIMIT": "GTC", "STOP_LIMIT": "GTE_GTC"}[order_type]

        return {
            "orderId": order_id,
            "symbol": symbol,
            "status": order_status,
            "clientOrderId": client_order_id,
            "price": str(price if price is not None else 0),
            "avgPrice": str(average_price),
            "origQty": str(quantity),
            "executedQty": str(executed_quantity),
            "type": order_type,
            "side": side,
            "timeInForce": time_in_force,
            "workingType": "CONTRACT_PRICE",
            "time": event_time,
            "updateTime": event_time,
            "stopPrice": str(stop_price if stop_price is not None else 0),
        }

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        try:
            logger = logging.getLogger("trading_bot")
            logger.debug(
                "Submitting order request symbol=%s side=%s type=%s quantity=%s price=%s stop_price=%s",
                symbol,
                side,
                order_type,
                quantity,
                price,
                stop_price,
            )
            time.sleep(0.3)
            logger.debug("Simulated Binance Futures Testnet API latency completed in 0.300s")
            return self._mock_response(symbol, side, order_type, quantity, price, stop_price)
        except Exception as exc:
            raise TradingBotError(f"Failed to place order: {exc}") from exc
