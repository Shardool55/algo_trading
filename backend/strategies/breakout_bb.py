import pandas as pd
from typing import Dict
from .base import StrategyBase

class BreakoutBB(StrategyBase):
    name = "breakout_bb"

    def positions(self, df: pd.DataFrame, params: Dict) -> pd.Series:
        lb = int(params.get('lookback', 20))
        num_std = float(params.get('num_std', 2.0))
        px = df['close']
        m = px.rolling(lb).mean()
        sd = px.rolling(lb).std(ddof=0)
        upper = m + num_std * sd
        pos = (px > upper).astype(int)  # breakout long, else flat
        return pos.reindex(df.index).fillna(0)
