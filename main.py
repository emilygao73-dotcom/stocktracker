from fastapi import FastAPI
import yfinance as yf

app = FastAPI()


@app.get("/price/{ticker}")
def get_price(ticker: str):
    ticker = ticker.upper()
    price = yf.Ticker(ticker).fast_info["last_price"]
    return {"ticker": ticker, "price": round(price, 2)}