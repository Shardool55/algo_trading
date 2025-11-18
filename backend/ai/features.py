import numpy as np
import pandas as pd

def compute_features(df: pd.DataFrame) -> dict:
    px = df['close']
    ret = px.pct_change().dropna()
    # Trendiness via R^2 of linear fit to log price
    x = np.arange(len(px.dropna()))
    y = np.log(px.dropna().values)
    if len(x) > 5:
        coef = np.polyfit(x, y, 1)
        yhat = np.polyval(coef, x)
        ss_res = ((y - yhat)**2).sum()
        ss_tot = ((y - y.mean())**2).sum()
        r2 = 1 - ss_res/ss_tot if ss_tot != 0 else 0
    else:
        r2 = 0.0
    above_sma200 = float((px > px.rolling(200).mean()).mean()) if len(px) >= 200 else float((px > px.rolling(max(10,len(px)//3)).mean()).mean())
    vol = float(ret.std() * np.sqrt(252))
    atr_like = float((df['high'] - df['low']).rolling(14).mean().dropna().mean() or 0)
    med_vol = float(df['volume'].median() or 0)
    ac1 = float(ret.autocorr(lag=1) or 0)
    return {
        "trend_r2": r2,
        "%above_sma": above_sma200,
        "ann_vol": vol,
        "atr_like": atr_like,
        "median_volume": med_vol,
        "lag1_autocorr": ac1
    }
