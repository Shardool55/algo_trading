from typing import Dict
import pandas as pd

class StrategyBase:
    name: str = "base"
    def positions(self, df: pd.DataFrame, params: Dict) -> pd.Series:
        raise NotImplementedError
