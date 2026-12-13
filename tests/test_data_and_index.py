"""Tests for the synthetic charge table. No model download."""

from __future__ import annotations

from hospital_data import generate_mock_data, load_data


def test_generate_and_load_mock_data(tmp_path):
    csv_path = tmp_path / "hospital_charges.csv"
    generate_mock_data(str(csv_path))
    df = load_data(str(csv_path))
    assert len(df) == 4
    assert "Provider_Name" in df.columns
    assert df["Average_Covered_Charges"].max() == 18000
    assert set(df["Provider_Name"]) == {
        "General Hospital A",
        "Specialized Cardiac Center B",
        "Rural Community Clinic C",
        "Urban Medical Facility D",
    }
