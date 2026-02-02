import pandas as pd

def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    df = df.dropna(how="all")
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].str.strip()
    return df
