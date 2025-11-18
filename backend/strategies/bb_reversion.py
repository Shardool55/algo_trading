import pandas as pd
from typing import Dict
from .base import StrategyBase

class BBReversion(StrategyBase):
    name = "bb_reversion"

    def positions(self, df: pd.DataFrame, params: Dict) -> pd.Series:
        lb = int(params.get('lookback', 20))
        num_std = float(params.get('num_std', 2.0))
        px = df['close']
        m = px.rolling(lb).mean()
        sd = px.rolling(lb).std(ddof=0)
        lower = m - num_std * sd
        pos = (px < lower).astype(int)  # buy on lower band touch
        return pos.reindex(df.index).fillna(0)
