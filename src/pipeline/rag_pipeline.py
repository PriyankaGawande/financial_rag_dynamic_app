
from src.ingestion.load_data import load_stock_news
from src.embeddings.embedder import Embedder
from src.factory.component_factory import create_retriever
from src.llm.llm_loader import get_summarizer
from src.utils.config_loader import load_config
from src.utils.logger import get_logger

logger = get_logger(__name__)

class DynamicRAG:
    def __init__(self, config_path='config/config.yaml', refresh=False):
        cfg = load_config(config_path)
        data_path = cfg['data']['source_path']
        logger.info('Loading documents...')
        self.docs = load_stock_news(data_path)
        self.embedder = Embedder(cfg['embeddings']['model_name'])
        texts = [d.get('content','') for d in self.docs]
        logger.info('Computing embeddings...')
        self.doc_embeddings = self.embedder.embed_bulk(texts)
        self.retriever = create_retriever(self.doc_embeddings.shape[1])
        self.retriever.build_index(self.docs, self.doc_embeddings)
        self.summarizer = get_summarizer()
        logger.info('RAG pipeline initialized.')

    def answer(self, query: str, top_k=None):
        cfg = load_config()
        top_k = top_k or cfg['retriever'].get('top_k', 3)
        qvec = self.embedder.embed_text(query)
        results = self.retriever.retrieve(qvec, top_k=top_k)
        summary = self.summarizer(results, query)
        sources = [{ 'title': r.get('title'), 'link': r.get('link'), 'ticker': r.get('ticker'), 'score': r.get('_score') } for r in results]
        return { 'query': query, 'summary': summary, 'sources': sources }
