from fastapi import FastAPI
from backend.stock_service import get_stock_data, get_signals

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Stock Analysis API Running"
    }


@app.get("/stock/{ticker}")
def stock(ticker: str):

    data = get_stock_data(ticker)

    return {
        "ticker": ticker,
        "rows": len(data),
        "latest_close": float(data["Close"].iloc[-1])
    }


@app.get("/signals/{ticker}")
def signals(ticker: str):

    return get_signals(ticker)