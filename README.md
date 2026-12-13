# rag-streamlit-langchain

## In plain language

This is a local retrieval demo over four synthetic hospital-charge rows. The data file is generated in code. It is not a hospital's claims extract.

Who it is for: someone who wants a small retrieval example without an API key.

How it works:

1. `hospital_data.py` writes and reloads the synthetic table.
2. Optional: the Streamlit app embeds those rows and asks a local GPT-2 model. That step downloads models.
3. The default test never downloads a model. It only checks the synthetic table.

Quickstart:

```bash
python -m venv .venv && source .venv/bin/activate
pip install pytest pandas numpy
pytest -q
```

To open the app, also install the packages in `requirements.txt` and run `streamlit run Streamlit_Langchain_RAG_LLM.py`. Limits: four fake hospitals, not a retrieval benchmark.

Local retrieval-augmented generation over a synthetic hospital-charges dataset: sentence-transformer embeddings, FAISS vector search and a local GPT-2 generator, served through a Streamlit app. No external APIs or keys required.

```bash
pip install streamlit torch transformers sentence-transformers faiss-cpu langchain pandas numpy
streamlit run Streamlit_Langchain_RAG_LLM.py
```

For a local-first RAG platform with enforced citations and a measured retrieval ablation, see [DocuMind](https://github.com/cdtalley/DocuMind).
