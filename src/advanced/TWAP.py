
import time

def place_twap_order(bot):
    symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
    side = input("Side (BUY/SELL): ").strip().upper()
    total_qty = float(input("Total Quantity: ").strip())
    slices = int(input("Number of slices: ").strip())
    delay = float(input("Delay between slices (sec): ").strip())

    qty_per_slice = total_qty / slices
    print(f"Placing TWAP order in {slices} slices of {qty_per_slice} each.")
    for i in range(slices):
        bot.place_market_order(symbol, side, qty_per_slice)
        print(f"Slice {i+1}/{slices} executed.")
        time.sleep(delay)
