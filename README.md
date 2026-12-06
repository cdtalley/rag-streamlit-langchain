# rag-streamlit-langchain
Local retrieval-augmented generation over a synthetic hospital-charges dataset: sentence-transformer embeddings, FAISS vector search and a local GPT-2 generator, served through a Streamlit app. No external APIs or keys required.

```bash
pip install streamlit torch transformers sentence-transformers faiss-cpu langchain pandas numpy
streamlit run Streamlit_Langchain_RAG_LLM.py
```

For a local-first RAG platform with enforced citations and a measured retrieval ablation, see [DocuMind](https://github.com/cdtalley/DocuMind).
