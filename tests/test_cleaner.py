import pandas as pd
from processing.cleaner import clean

def test_clean():
    df = pd.DataFrame({"a": ["x", "x", None]})
    cleaned = clean(df)
    assert len(cleaned) == 1
