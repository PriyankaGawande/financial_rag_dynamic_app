
import json
from typing import List, Dict

def load_stock_news(path: str) -> List[Dict]:
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    docs = []
    if isinstance(raw, dict):
        for ticker, articles in raw.items():
            for i, art in enumerate(articles):
                docs.append({
                    "id": art.get("id") or art.get("link") or f"{ticker}_{i}",
                    "ticker": art.get("ticker", ticker),
                    "title": art.get("title", ""),
                    "link": art.get("link", ""),
                    "content": art.get("full_text", "") or art.get("content", "")
                })
    elif isinstance(raw, list):
        for art in raw:
            docs.append({
                "id": art.get("id") or art.get("link"),
                "ticker": art.get("ticker"),
                "title": art.get("title", ""),
                "link": art.get("link", ""),
                "content": art.get("full_text", "") or art.get("content", "")
            })
    return docs
