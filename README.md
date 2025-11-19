
Dynamic Financial News RAG Chatbot
----------------------------------
This package contains a modular, configuration-driven Retrieval-Augmented Generation (RAG)
chatbot that answers questions about financial news stored in data/stock_news.json.

Structure highlights:
- config/config.yaml : runtime configuration (models, retriever type, top_k)
- src/* : modular components (ingestion, embeddings, retriever, llm loader, pipeline, api)
- ui/streamlit_app.py : simple Streamlit UI
- tests/ : simple pytest tests

Run (example):
1. python -m venv venv && activate venv
2. pip install -r requirements.txt
3. uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
4. streamlit run ui/streamlit_app.py

## Running in Docker
docker build -t rag-chatbot .
docker run -p 8000:8000 rag-chatbot