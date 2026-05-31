import yfinance as yf
import matplotlib.pyplot as plt

stock = yf.download("RELIANCE.NS", period="2y")

stock["SMA50"] = stock["Close"].rolling(50).mean()
stock["SMA200"] = stock["Close"].rolling(200).mean()

stock["Signal"] = 0
stock.loc[stock["SMA50"] > stock["SMA200"], "Signal"] = 1
stock["Position"] = stock["Signal"].diff()

buy_signals = stock[stock["Position"] == 1]
sell_signals = stock[stock["Position"] == -1]

plt.figure(figsize=(14,7))

plt.plot(stock.index, stock["Close"], label="Close")
plt.plot(stock.index, stock["SMA50"], label="SMA50")
plt.plot(stock.index, stock["SMA200"], label="SMA200")

plt.scatter(
    buy_signals.index,
    buy_signals["Close"],
    marker="^",
    s=100,
    label="BUY"
)

plt.scatter(
    sell_signals.index,
    sell_signals["Close"],
    marker="v",
    s=100,
    label="SELL"
)

plt.title("Reliance Golden Cross Strategy")
plt.legend()

plt.show()