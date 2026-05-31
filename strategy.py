import yfinance as yf

stock = yf.download("RELIANCE.NS", period="2y")

stock["SMA50"] = stock["Close"].rolling(50).mean()
stock["SMA200"] = stock["Close"].rolling(200).mean()

stock["Signal"] = 0

stock.loc[
    stock["SMA50"] > stock["SMA200"],
    "Signal"
] = 1

stock["Position"] = stock["Signal"].diff()

signals = stock[stock["Position"] != 0]

print("\nSignals Found:\n")
print(signals[["Close", "SMA50", "SMA200", "Position"]].dropna())

print(stock[["Close", "SMA50", "SMA200"]].tail())