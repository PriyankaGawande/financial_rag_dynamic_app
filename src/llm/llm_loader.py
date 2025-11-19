
from src.utils.config_loader import load_config
from src.utils.logger import get_logger
logger = get_logger(__name__)

def get_summarizer():
    cfg = load_config()['llm']
    if not cfg.get('use_api'):
        from src.summarizer.fallback import summarize_documents
        logger.info("Using local fallback summarizer.")
        return summarize_documents
    else:
        # placeholder for provider integration
        raise NotImplementedError("External LLM provider not implemented in this template.")
