
from abc import ABC, abstractmethod

class BaseRetriever(ABC):
    @abstractmethod
    def build_index(self, docs, embeddings):
        raise NotImplementedError

    @abstractmethod
    def retrieve(self, query_vec, top_k=3):
        raise NotImplementedError
