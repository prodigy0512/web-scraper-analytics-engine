import pandas as pd

def daily_summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.head(100)
