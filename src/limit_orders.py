import logging
from simplified_bot import BasicBot

class LimitOrder(BasicBot):
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float):
        """Place a limit order on Binance Futures Testnet."""
        try:
            logging.info(f"Placing LIMIT order | {side} {quantity} {symbol} at {price}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )
            logging.info(f"Limit order placed successfully: {order['orderId']}")
            return order
        except Exception as e:
            logging.error(f"Limit order failed: {e}")
            return None
