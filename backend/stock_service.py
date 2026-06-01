import yfinance as yf


def get_stock_data(ticker):

    stock = yf.download(
        ticker,
        period="5d",
        auto_adjust=True
    )

    if hasattr(stock.columns, "levels"):
        stock.columns = stock.columns.get_level_values(0)

    return stock


def get_signals(ticker):

    stock = yf.download(
        ticker,
        period="1y",
        auto_adjust=True
    )

    if hasattr(stock.columns, "levels"):
        stock.columns = stock.columns.get_level_values(0)

    stock["SMA50"] = stock["Close"].rolling(50).mean()
    stock["SMA200"] = stock["Close"].rolling(200).mean()

    latest = stock.iloc[-1]

    signal = "HOLD"

    if latest["SMA50"] > latest["SMA200"]:
        signal = "BUY"
    elif latest["SMA50"] < latest["SMA200"]:
        signal = "SELL"

    return {
        "ticker": ticker,
        "close": round(float(latest["Close"]), 2),
        "sma50": round(float(latest["SMA50"]), 2),
        "sma200": round(float(latest["SMA200"]), 2),
        "signal": signal
    }