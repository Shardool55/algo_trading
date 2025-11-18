from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel

Horizon = Literal["5y","3y","1y","6m","3m","1m","1w","1d"]
Timeframe = Literal["1D","1Min","5Min","15Min"]

class DataRequest(BaseModel):
    source: Literal["csv","alpaca"]
    symbol: Optional[str] = None
    timeframe: Timeframe = "1D"
    horizon: Horizon = "1y"

class StrategySpec(BaseModel):
    name: Literal[
        "sma_crossover",
        "momentum_ts",
        "breakout_bb",
        "bb_reversion",
        "pairs"
    ]
    params: Dict[str, Any]
    capital: float = 10000.0
    execution: Literal["next_open","next_close"] = "next_close"

class CompareRequest(BaseModel):
    dataset_id: str
    strategies: List[StrategySpec]

class AIRequest(BaseModel):
    dataset_id: Optional[str] = None
    symbol: Optional[str] = None
    capital: float
    risk: Literal["low","medium","high"]
    expected_return: float  # e.g., 0.12
    timeframe: Timeframe = "1D"
    horizon: Horizon = "1y"
