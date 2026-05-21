from bot.client import BinanceClient


class OrderManager:
    def __init__(self, client: BinanceClient, logger) -> None:
        self.client = client
        self.logger = logger

    def place_market_order(self, symbol, side, quantity) -> dict:
        self.logger.info("Placing MARKET order...")
        order_response = self.client.place_order(symbol=symbol, side=side, order_type="MARKET", quantity=quantity)
        self.logger.info(
            "MARKET order processed with orderId=%s status=%s",
            order_response["orderId"],
            order_response["status"],
        )
        return order_response

    def place_limit_order(self, symbol, side, quantity, price) -> dict:
        self.logger.info("Placing LIMIT order...")
        order_response = self.client.place_order(
            symbol=symbol,
            side=side,
            order_type="LIMIT",
            quantity=quantity,
            price=price,
        )
        self.logger.info("LIMIT order processed with orderId=%s status=%s",
            order_response["orderId"], order_response["status"])
        return order_response

    def place_stop_limit_order(self, symbol, side, quantity, price, stop_price) -> dict:
        self.logger.info("Placing STOP_LIMIT order...")
        order_response = self.client.place_order(
            symbol=symbol,
            side=side,
            order_type="STOP_LIMIT",
            quantity=quantity,
            price=price,
            stop_price=stop_price,
        )
        self.logger.info(
            "STOP_LIMIT order processed with orderId=%s status=%s",
            order_response["orderId"],
            order_response["status"],
        )
        return order_response
