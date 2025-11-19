
from sentence_transformers import SentenceTransformer
from src.utils.config_loader import load_config
from src.utils.logger import get_logger
logger = get_logger(__name__)

class Embedder:
    def __init__(self, model_name=None):
        cfg = load_config()
        model_name = model_name or cfg['embeddings']['model_name']
        logger.info(f"Loading embedder model: {model_name}")
        self.model = SentenceTransformer(model_name)

    def embed_text(self, text: str):
        return self.model.encode([text], convert_to_numpy=True)[0]

    def embed_bulk(self, texts, batch_size=None):
        batch_size = batch_size or load_config()['embeddings'].get('batch_size', 32)
        return self.model.encode(texts, convert_to_numpy=True, show_progress_bar=True)
