class Validators:
    @staticmethod
    def validate_symbol(symbol: str) -> str:
        normalized_symbol = (symbol or "").upper().strip()
        if not normalized_symbol.endswith(("USDT", "BUSD")):
            raise ValueError("Symbol must end with USDT or BUSD (e.g., BTCUSDT)")
        return normalized_symbol

    @staticmethod
    def validate_side(side: str) -> str:
        normalized_side = (side or "").upper().strip()
        if normalized_side not in {"BUY", "SELL"}:
            raise ValueError("Side must be BUY or SELL")
        return normalized_side

    @staticmethod
    def validate_order_type(order_type: str) -> str:
        normalized_order_type = (order_type or "").upper().strip()
        if normalized_order_type not in {"MARKET", "LIMIT", "STOP_LIMIT"}:
            raise ValueError("Order type must be MARKET, LIMIT, or STOP_LIMIT")
        return normalized_order_type

    @staticmethod
    def validate_quantity(qty: str) -> float:
        try:
            normalized_quantity = float(qty)
        except (TypeError, ValueError) as exc:
            raise ValueError("Quantity must be a valid number") from exc
        if normalized_quantity <= 0 or normalized_quantity > 1000:
            raise ValueError("Quantity must be greater than 0 and less than or equal to 1000")
        return normalized_quantity

    @staticmethod
    def validate_price(price: str, order_type: str):
        if order_type == "MARKET":
            return None
        if price in (None, ""):
            raise ValueError("Price is required for LIMIT and STOP_LIMIT orders")
        try:
            normalized_price = float(price)
        except (TypeError, ValueError) as exc:
            raise ValueError("Price must be a valid number") from exc
        if normalized_price <= 0:
            raise ValueError("Price must be greater than 0")
        return normalized_price

    @staticmethod
    def validate_stop_price(stop_price: str, order_type: str):
        if order_type != "STOP_LIMIT":
            return None
        if stop_price in (None, ""):
            raise ValueError("Stop price is required for STOP_LIMIT orders")
        try:
            normalized_stop_price = float(stop_price)
        except (TypeError, ValueError) as exc:
            raise ValueError("Stop price must be a valid number") from exc
        if normalized_stop_price <= 0:
            raise ValueError("Stop price must be greater than 0")
        return normalized_stop_price
