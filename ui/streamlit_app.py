
import streamlit as st
import requests, os, yaml
cfg = yaml.safe_load(open('config/config.yaml'))

API_URL = os.getenv('API_URL', 'http://127.0.0.1:8080')
st.title(cfg['ui'].get('title','RAG Chatbot'))

query = st.text_input('Ask about recent financial news')
top_k = st.slider('Top K articles', 1, 5, cfg['retriever'].get('top_k',3))

if st.button('Ask'):
    if not query.strip():
        st.warning('Please enter a question')
    else:
        with st.spinner('Querying...'):
            r = requests.post(f"{API_URL}/chat", json={'query': query, 'top_k': top_k})
            if r.status_code == 200:
                data = r.json()
                st.subheader('Summary')
                st.write(data.get('summary'))
                st.subheader('Sources')
                for s in data.get('sources', []):
                    st.markdown(f"- **{s.get('title')}** (Ticker: {s.get('ticker')})")
                    if s.get('link'): st.markdown(f"  - Link: {s.get('link')}")
                    st.markdown(f"  - Score: {s.get('score'):.3f}")
            else:
                st.error(f'API error: {r.status_code} {r.text}')
