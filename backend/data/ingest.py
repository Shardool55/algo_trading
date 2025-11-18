import io
import uuid
import pandas as pd
from typing import Optional
from datetime import datetime
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit
from .cache import save_dataset
from .utils import resolve_horizon
from ..deps import ALPACA_API_KEY_ID, ALPACA_API_SECRET_KEY

CSV_ALIASES = {
    'date':'timestamp','time':'timestamp','timestamp':'timestamp','Datetime':'timestamp',
    'open':'open','Open':'open','high':'high','High':'high','low':'low','Low':'low',
    'close':'close','Close':'close','adj_close':'close','Adj Close':'close',
    'volume':'volume','Volume':'volume'
}

# Map our timeframe strings to Alpaca TimeFrame enum
TF_MAP = {
    "1D": TimeFrame.Day,
    "1Min": TimeFrame.Minute,
    "5Min": TimeFrame(5, TimeFrameUnit.Minute),
    "15Min": TimeFrame(15, TimeFrameUnit.Minute),
}

async def ingest_csv(file_bytes: bytes) -> str:
    df = pd.read_csv(io.BytesIO(file_bytes))
    df = _normalize_columns(df)
    dataset_id = str(uuid.uuid4())
    save_dataset(df, dataset_id)
    return dataset_id

async def ingest_alpaca(symbol: str, timeframe: str, horizon: str) -> str:
    # Validate API keys are configured
    if not ALPACA_API_KEY_ID or not ALPACA_API_SECRET_KEY:
        raise ValueError(
            "Alpaca API keys are not configured. Please set ALPACA_API_KEY_ID and ALPACA_API_SECRET_KEY "
            "in your .env file. See README.md for setup instructions."
        )
    
    # Validate timeframe
    if timeframe not in TF_MAP:
        raise ValueError(f"Unsupported timeframe: {timeframe}. Supported: {list(TF_MAP.keys())}")
    
    try:
        # Initialize Alpaca client
        client = StockHistoricalDataClient(ALPACA_API_KEY_ID, ALPACA_API_SECRET_KEY)
        
        # Resolve date range
        start, end = resolve_horizon(horizon)
        tf = TF_MAP[timeframe]
        
        # Create request
        request_params = StockBarsRequest(
            symbol_or_symbols=[symbol.upper()],
            timeframe=tf,
            start=start,
            end=end,
            limit=10000,
            adjustment="raw"
        )
        
        # Fetch data
        bars = client.get_stock_bars(request_params)
        
        # Access bars from BarSet - bars.data is a dict with symbol keys
        symbol_upper = symbol.upper()
        if not bars or not bars.data or symbol_upper not in bars.data:
            raise ValueError(f"No data returned from Alpaca for symbol {symbol}. Check symbol/plan/timeframe.")
        
        # Get bars for the symbol
        symbol_bars = bars.data[symbol_upper]
        if not symbol_bars:
            raise ValueError(f"No bars returned from Alpaca for symbol {symbol}. Check symbol/plan/timeframe.")
        
        # Convert bars to list of dicts
        data = []
        for bar in symbol_bars:
            data.append({
                'timestamp': bar.timestamp,
                'open': float(bar.open),
                'high': float(bar.high),
                'low': float(bar.low),
                'close': float(bar.close),
                'volume': int(bar.volume)
            })
        
        df = pd.DataFrame(data)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df[["timestamp","open","high","low","close","volume"]].sort_values('timestamp')
        
        dataset_id = str(uuid.uuid4())
        save_dataset(df, dataset_id)
        return dataset_id
        
    except ValueError:
        # Re-raise ValueError as-is
        raise
    except Exception as e:
        error_msg = str(e)
        if "401" in error_msg or "Unauthorized" in error_msg or "authentication" in error_msg.lower():
            raise ValueError(
                "401 Unauthorized: Invalid or missing Alpaca API credentials. "
                "Please check your ALPACA_API_KEY_ID and ALPACA_API_SECRET_KEY in the .env file. "
                "Make sure you're using valid API keys from your Alpaca account."
            )
        elif "403" in error_msg or "Forbidden" in error_msg or "subscription" in error_msg.lower():
            raise ValueError(
                f"403 Forbidden: Your Alpaca account subscription does not permit accessing this data. "
                f"Error: {error_msg}. "
                f"Note: This may occur if requesting very recent data. The system automatically uses "
                f"yesterday as the end date to avoid this issue. If you still see this error, it may be "
                f"due to minute-level data restrictions. Try using daily (1D) timeframe or check your Alpaca plan."
            )
        raise ValueError(f"Error fetching data from Alpaca: {error_msg}")

def _normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    cols = {}
    for c in df.columns:
        cols[c] = CSV_ALIASES.get(c, CSV_ALIASES.get(c.lower(), c))
    df = df.rename(columns=cols)
    needed = ["timestamp","open","high","low","close","volume"]
    missing = [c for c in needed if c not in df.columns]
    if missing:
        raise ValueError(f"CSV missing columns: {missing}")
    return df[needed]
