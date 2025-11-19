
from src.pipeline.rag_pipeline import DynamicRAG

def test_dynamic_rag_loads():
    rag = DynamicRAG()
    resp = rag.answer('Any updates on Apple?', top_k=2)
    assert 'summary' in resp
    assert isinstance(resp['summary'], str)
    assert 'sources' in resp
