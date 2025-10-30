from market_orders import MarketOrder
from limit_orders import LimitOrder
from advanced.oco import place_oco_order
from advanced.TWAP import place_twap_order

import logging

# Logger setup
logging.basicConfig(filename="bot.log", level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(message)s")

def main():
    print("=== Binance Futures Trading Bot (Testnet) ===")

    print("\nChoose order type:")
    print("1. Market Order")
    print("2. Limit Order")
    print("3. OCO Order (Bonus)")
    print("4. TWAP Order (Bonus)")
    choice = input("Your choice (1-4): ").strip()

    symbol = input("Symbol (e.g., BTCUSDT): ").upper()
    side = input("Side (BUY/SELL): ").upper()
    qty = float(input("Quantity: "))

    if choice == "1":
        bot = MarketOrder()
        bot.place_market_order(symbol, side, qty)

    elif choice == "2":
        bot = LimitOrder()
        price = float(input("Limit price: "))
        bot.place_limit_order(symbol, side, qty, price)

    elif choice == "3":
        bot = place_oco_order()
        tp = float(input("Take-Profit Price: "))
        sl = float(input("Stop-Loss Price: "))
        bot.place_oco_order(symbol, side, qty, tp, sl)

    elif choice == "4":
        bot = place_twap_order()
        slices = int(input("How many slices? "))
        delay = int(input("Delay between slices (seconds): "))
        bot.place_twap_order(symbol, side, qty, slices, delay)

    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
