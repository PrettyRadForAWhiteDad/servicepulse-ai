from services.retrieval import RetrievalEngine


def test_retrieval_returns_citations():
    engine = RetrievalEngine()
    results = engine.retrieve("SLA inventory carrier backlog", max_results=5)
    assert results
    assert all(item["citation"].startswith("[") for item in results)
