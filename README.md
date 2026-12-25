# rag-streamlit-langchain

This Streamlit app lets you ask questions about a small made-up hospital charge table and get answers grounded in the matching rows. It shows how retrieval-augmented generation can work fully offline, without API keys.

Local retrieval-augmented generation over a synthetic hospital-charges dataset: sentence-transformer embeddings, FAISS vector search and a local GPT-2 generator, served through a Streamlit app. No external APIs or keys required.

```bash
pip install -r requirements.txt
streamlit run Streamlit_Langchain_RAG_LLM.py
```

For a local-first RAG platform with enforced citations and a measured retrieval ablation, see [DocuMind](https://github.com/cdtalley/DocuMind).
