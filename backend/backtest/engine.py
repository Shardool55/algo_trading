import pandas as pd
from typing import Dict, Tuple
from .metrics import equity_curve, max_drawdown, sharpe, annualize_mean, annualize_vol

PER_YEAR = {"1D":252, "1Min":252*390, "5Min":252*78, "15Min":252*26}

class Backtester:
    def __init__(self, timeframe: str = "1D", execution: str = "next_close"):
        self.timeframe = timeframe
        self.exec = execution

    def run_single(self, df: pd.DataFrame, pos: pd.Series, capital: float = 10000.0) -> Dict:
        # enforce next-bar execution
        px = df['close']
        ret = px.pct_change().fillna(0)
        pos_shift = pos.shift(1).fillna(0)
        strat_ret = ret * pos_shift
        eq = equity_curve(strat_ret)
        eq *= capital
        mdd = max_drawdown(eq)
        ppy = PER_YEAR.get(self.timeframe, 252)
        out = {
            "total_return": float(eq.iloc[-1]/eq.iloc[0] - 1),
            "cagr": float((eq.iloc[-1]/eq.iloc[0]) ** (ppy/len(eq)) - 1) if len(eq)>0 else 0.0,
            "ann_vol": float(annualize_vol(strat_ret, ppy)),
            "sharpe": float(sharpe(strat_ret, ppy)),
            "max_drawdown": float(mdd),
            "equity_curve": eq.rename("equity").to_frame(),
        }
        return out
