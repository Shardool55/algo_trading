import pandas as pd
from typing import Dict
from .base import StrategyBase

class PairsBasic(StrategyBase):
    name = "pairs"

    def positions(self, df: pd.DataFrame, params: Dict) -> pd.DataFrame:
        # df must contain two symbols as MultiIndex columns: ('AAPL','close'), ('MSFT','close')
        a = params.get('symbol_A')
        b = params.get('symbol_B')
        look = int(params.get('lookback', 60))
        entry = float(params.get('entry_z', 2.0))
        exitz = float(params.get('exit_z', 0.5))
        pxA = df[(a,'close')]
        pxB = df[(b,'close')]
        spread = pxA - pxB
        z = (spread - spread.rolling(look).mean()) / (spread.rolling(look).std(ddof=0))
        long_spread = z < -entry
        short_spread = z > entry
        flat = z.abs() < exitz
        posA = pd.Series(0, index=df.index)
        posB = pd.Series(0, index=df.index)
        posA[long_spread] = 1;  posB[long_spread] = -1
        posA[short_spread] = -1; posB[short_spread] = 1
        posA[flat] = 0; posB[flat] = 0
        return pd.DataFrame({a: posA, b: posB})
