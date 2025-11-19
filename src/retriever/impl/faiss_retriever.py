
import faiss, numpy as np
from src.retriever.base_retriever import BaseRetriever
from src.utils.logger import get_logger
logger = get_logger(__name__)

class FaissRetriever(BaseRetriever):
    def __init__(self, dim):
        self.dim = dim
        self.index = faiss.IndexFlatIP(dim)
        self.metadata = []

    def build_index(self, docs, embeddings):
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        norms[norms==0] = 1e-9
        embs = (embeddings / norms).astype('float32')
        self.index.add(embs)
        self.metadata = docs
        logger.info(f"FAISS index built with {len(docs)} docs.")

    def retrieve(self, query_vec, top_k=3):
        q = query_vec / (np.linalg.norm(query_vec) + 1e-9)
        q = q.astype('float32').reshape(1, -1)
        scores, ids = self.index.search(q, top_k)
        results = []
        for s, idx in zip(scores[0], ids[0]):
            if idx < 0: continue
            doc = self.metadata[idx].copy()
            doc['_score'] = float(s)
            results.append(doc)
        return results
