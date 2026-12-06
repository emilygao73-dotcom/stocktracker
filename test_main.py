from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def fake_ticker(price):
    mock = MagicMock()
    mock.fast_info = {"last_price": price}
    return mock


@patch("main.yf.Ticker")
def test_price_returns_ticker_and_price(mock_ticker):
    mock_ticker.return_value = fake_ticker(189.8412)

    response = client.get("/price/AAPL")

    assert response.status_code == 200
    assert response.json() == {"ticker": "AAPL", "price": 189.84}


@patch("main.yf.Ticker")
def test_ticker_is_uppercased(mock_ticker):
    mock_ticker.return_value = fake_ticker(100.0)

    response = client.get("/price/aapl")

    assert response.json()["ticker"] == "AAPL"