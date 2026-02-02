import pandas as pd
import numpy as np

def transform(df: pd.DataFrame) -> pd.DataFrame:
    df["row_id"] = np.arange(len(df))
    return df
