import re
from typing import List, Dict

def summarize_documents(docs: List[Dict], query: str, max_sentences=4) -> str:
    combined = "\n\n".join([d.get("content", "") for d in docs])
    if not combined.strip():
        return "No content available in retrieved documents."

    # Split into sentences
    sentences = re.split(r'(?<=[.!?]) +', combined)
    # Filter out very short or empty lines
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
    # Take top-N sentences
    summary = " ".join(sentences[:max_sentences])
    return summary if summary else "Not enough content to summarize."
