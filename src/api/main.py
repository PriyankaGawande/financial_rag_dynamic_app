
# Main file to run fastapi
from fastapi import FastAPI
from pydantic import BaseModel
from src.pipeline.rag_pipeline import DynamicRAG
import os

app = FastAPI(title='Dynamic Financial News RAG Chatbot')
rag = DynamicRAG()

class ChatRequest(BaseModel):
    query: str
    top_k: int = None

@app.get("/")
def root():
    return {"message": "RAG pipeline is running successfully"}

@app.get('/health')
def health():
    return {'status':'ok'}

@app.post('/chat')
def chat(req: ChatRequest):
    if not req.query or not req.query.strip():
        return {'error':'Empty query'}
    return rag.answer(req.query, top_k=req.top_k)
