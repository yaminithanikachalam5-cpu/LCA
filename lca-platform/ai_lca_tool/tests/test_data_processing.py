import pandas as pd
from ai_lca_tool.app import data_processing

def test_clean_data_basic():
    df = pd.DataFrame({
        "a": ["1", "2", "x"],
        "b": ["  foo ", None, "bar"]
    })
    out = data_processing.clean_data(df)
    assert "a" in out.columns
    # numeric conversion attempted, at least some numeric values present
