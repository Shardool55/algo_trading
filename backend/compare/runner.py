from typing import List, Dict
import pandas as pd

def compare_results(results: List[Dict]) -> pd.DataFrame:
    rows = []
    for r in results:
        rows.append({
            "strategy": r.get("strategy"),
            "total_return": r['metrics']['total_return'],
            "cagr": r['metrics']['cagr'],
            "ann_vol": r['metrics']['ann_vol'],
            "sharpe": r['metrics']['sharpe'],
            "max_drawdown": r['metrics']['max_drawdown'],
        })
    return pd.DataFrame(rows)
