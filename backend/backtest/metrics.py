import numpy as np
import pandas as pd

def equity_curve(returns: pd.Series) -> pd.Series:
    return (1 + returns.fillna(0)).cumprod()

def max_drawdown(equity: pd.Series) -> float:
    peak = equity.cummax()
    dd = (equity - peak) / peak
    return dd.min()

def annualize_mean(returns: pd.Series, periods_per_year: int) -> float:
    return returns.mean() * periods_per_year

def annualize_vol(returns: pd.Series, periods_per_year: int) -> float:
    return returns.std(ddof=0) * np.sqrt(periods_per_year)

def sharpe(returns: pd.Series, periods_per_year: int) -> float:
    vol = annualize_vol(returns, periods_per_year)
    if vol == 0:
        return 0.0
    return annualize_mean(returns, periods_per_year) / vol
