from src.search_tools import web_search
def test_web_search():
    res = web_search("capital of France", max_results=2)
    assert isinstance(res, list)
    assert all("url" in r for r in res)