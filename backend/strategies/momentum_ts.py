import pandas as pd
from typing import Dict
from .base import StrategyBase

class MomentumTS(StrategyBase):
    name = "momentum_ts"

    def positions(self, df: pd.DataFrame, params: Dict) -> pd.Series:
        lb = int(params.get('lookback_days', 63))
        thr = float(params.get('threshold', 0.0))
        px = df['close']
        rets = px.pct_change(lb)
        pos = (rets > thr).astype(int)
        return pos.reindex(df.index).fillna(0)
