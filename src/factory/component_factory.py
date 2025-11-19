
import importlib
from src.utils.config_loader import load_config

def create_retriever(dim):
    cfg = load_config()['retriever']
    t = cfg.get('type','faiss')
    if t == 'faiss':
        mod = importlib.import_module('src.retriever.impl.faiss_retriever')
        return mod.FaissRetriever(dim=dim)
    raise ValueError(f'Unknown retriever type: {t}')
