import yfinance as yf

stock = yf.download("RELIANCE.NS", period="1y")

stock["SMA50"] = stock["Close"].rolling(50).mean()

stock["SMA200"] = stock["Close"].rolling(200).mean()

print(stock[["Close", "SMA50", "SMA200"]].tail())