import pandas as pd
from ai_lca_tool.app import circularity

def test_circularity_example():
    res = circularity.calculate_example()
    assert "circularity" in res
    assert 0 <= res["circularity"] <= 1
