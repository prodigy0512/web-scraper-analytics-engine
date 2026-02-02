import pandas as pd

def basic_metrics(df: pd.DataFrame) -> dict:
    return {
        "rows": len(df),
        "columns": len(df.columns)
    }
