from src.fact_checker import check_fact
def test_fact_check():
    out = check_fact("The capital of France is Paris.")
    assert "initial" in out
    assert "final" in out