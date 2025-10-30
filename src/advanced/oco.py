# src/advanced/oco.py
def place_oco_order(bot):
    symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
    side = input("Side (BUY/SELL): ").strip().upper()
    quantity = float(input("Quantity: ").strip())
    take_profit = float(input("Take-Profit Price: ").strip())
    stop_loss = float(input("Stop-Loss Price: ").strip())

    print(f"OCO Order placed for {symbol} with TP={take_profit} and SL={stop_loss}")
    # Implement actual OCO using bot.client.futures_create_order with STOP/TAKE_PROFIT
