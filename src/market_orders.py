import logging
from simplified_bot import BasicBot

class MarketOrder(BasicBot):
    def place_market_order(self, symbol: str, side: str, quantity: float):
        """Place a simple market order."""
        try:
            logging.info(f"Placing MARKET order | {side} {quantity} {symbol}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logging.info(f"Market order successful: {order['orderId']}")
            return order
        except Exception as e:
            logging.error(f"Market order failed: {e}")
            return None
