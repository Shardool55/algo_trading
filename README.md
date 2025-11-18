# Algo Trading Web App (Streamlit + FastAPI)

Python-native, fluid UI with Streamlit on top of a FastAPI backend. Upload CSV or fetch via Alpaca, run parameterized backtests for Trend-Following and Mean-Reversion, compare strategies, and get an AI strategy recommendation via Groq `llama-3.1-8b-instant`. Paper trading via Alpaca (US equities). No commissions. Localhost only.

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
cp .env.example .env  # fill in keys

# Terminal 1 (backend)
uvicorn backend.main:app --reload

# Terminal 2 (frontend)
streamlit run frontend/app.py
```

## .env

```
ALPACA_API_KEY_ID=your_key
ALPACA_API_SECRET_KEY=your_secret
ALPACA_PAPER_BASE=https://paper-api.alpaca.markets
ALPACA_DATA_BASE=https://data.alpaca.markets
GROQ_API_KEY=your_groq_key
```

## Notes

- Supported horizons: 5y, 3y, 1y, 6m, 3m, 1m, 1w, 1d
- Timeframes: 1D, 1Min, 5Min, 15Min (data availability depends on Alpaca plan)
- Strategies: SMA Crossover, Momentum (TS), Breakout (Bollinger), Bollinger Reversion, Pairs (basic)
- No commissions, no slippage, single-user, US equities, paper only.

---
