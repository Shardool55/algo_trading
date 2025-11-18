import os
import pandas as pd
from ..deps import DATA_DIR

_DEF = {
    "cols": ["timestamp","open","high","low","close","volume"]
}

def dataset_path(dataset_id: str) -> str:
    return os.path.join(DATA_DIR, f"{dataset_id}.parquet")

def save_dataset(df: pd.DataFrame, dataset_id: str) -> str:
    p = dataset_path(dataset_id)
    df.to_parquet(p, engine='fastparquet')
    return dataset_id

def load_dataset(dataset_id: str) -> pd.DataFrame:
    p = dataset_path(dataset_id)
    df = pd.read_parquet(p, engine='fastparquet')
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.set_index('timestamp').sort_index()
    return df
