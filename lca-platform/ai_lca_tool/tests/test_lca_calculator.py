import pandas as pd
from ai_lca_tool.app import lca_calculator

def test_calculate_example():
    res = lca_calculator.calculate_example()
    assert "score" in res
    assert res["score"] >= 0
