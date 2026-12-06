# stocktracker

A small API that returns the latest price for any stock ticker. Built with FastAPI and yfinance, tested with pytest, and deployed on Render with CI through GitHub Actions.

**Live:** https://your-app.onrender.com/price/AAPL

## Example

```
GET /price/AAPL
```

```json
{
  "ticker": "AAPL",
  "price": 123.45
}
```

## Run it locally

```bash
git clone https://github.com/<your-username>/stock-tracker.git
cd stock-tracker
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open http://localhost:8000/price/AAPL

FastAPI also generates interactive docs at http://localhost:8000/docs

## Tests

```bash
pytest
```

Tests run automatically on every push through GitHub Actions (`.github/workflows/test.yml`).

## Deployment

Hosted on Render. Every push to `main` triggers a redeploy.

Start command:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

## Tech

- Python, FastAPI, Uvicorn
- yfinance for market data
- pytest
- GitHub Actions for CI
- Render for hosting

## What I learned

- Git branching and pull request workflow
- Managing dependencies with virtual environments and `requirements.txt`
- Writing and automating tests with CI
- Deploying a web service and reading production logs

## Next steps

- Containerise with Docker
- Add price history and percentage change
- Cache responses to avoid hitting the data source on every request