"""Smoke tests for the RAG data helpers (no LLM download)."""

from __future__ import annotations

from pathlib import Path

import numpy as np

import Streamlit_Langchain_RAG_LLM as app


def test_generate_and_load_mock_data(tmp_path):
    csv_path = tmp_path / "hospital_charges.csv"
    app.generate_mock_data(str(csv_path))
    df = app.load_data(str(csv_path))
    assert len(df) == 4
    assert "Provider_Name" in df.columns
    assert df["Average_Covered_Charges"].max() == 18000


def test_create_faiss_index_roundtrip(tmp_path):
    csv_path = tmp_path / "hospital_charges.csv"
    df = app.load_data(str(csv_path))
    index, corpus = app.create_faiss_index(df, ["Provider_Name", "DRG_Definition"])
    assert len(corpus) == 4
    embedder = app.SentenceTransformer(app.EMBEDDING_MODEL)
    query = embedder.encode(["cardiac"], show_progress_bar=False).astype("float32")
    _distances, ids = index.search(query, 2)
    assert ids.shape == (1, 2)
    assert all(0 <= int(i) < 4 for i in ids[0])
    assert any("Cardiac" in corpus[int(i)] for i in ids[0])
