import pandas as pd
from typing import Dict
from .base import StrategyBase

class SmaCrossover(StrategyBase):
    name = "sma_crossover"

    def positions(self, df: pd.DataFrame, params: Dict) -> pd.Series:
        px = df['close']
        short = int(params.get('short_window', 20))
        long = int(params.get('long_window', 100))
        ma_type = params.get('ma_type', 'SMA').upper()
        s = px.rolling(short).mean() if ma_type=="SMA" else px.ewm(span=short).mean()
        l = px.rolling(long).mean()  if ma_type=="SMA" else px.ewm(span=long).mean()
        pos = (s > l).astype(int)  # 1 long, 0 flat
        return pos.reindex(df.index).fillna(0)
