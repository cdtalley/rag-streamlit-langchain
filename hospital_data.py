"""Synthetic hospital-charge rows for the local retrieval demo.

Four fictional providers. Not a hospital extract.
"""

from __future__ import annotations

import os

import pandas as pd


def generate_mock_data(csv_path: str) -> None:
    """Write a small synthetic charge table if the file is not already there."""
    if not os.path.exists(csv_path):
        data = {
            "Provider_Name": [
                "General Hospital A",
                "Specialized Cardiac Center B",
                "Rural Community Clinic C",
                "Urban Medical Facility D",
            ],
            "DRG_Definition": [
                "Cardiac Procedures",
                "Orthopedic Procedures",
                "Cardiac Procedures",
                "Pediatric Procedures",
            ],
            "Average_Covered_Charges": [15000, 12000, 18000, 8000],
        }
        pd.DataFrame(data).to_csv(csv_path, index=False)


def load_data(csv_path: str) -> pd.DataFrame:
    """Load the synthetic table, creating it when missing."""
    if not os.path.exists(csv_path):
        generate_mock_data(csv_path)
    df = pd.read_csv(csv_path)
    df.columns = [c.replace(" ", "_") for c in df.columns]
    return df.dropna(axis=0, how="any")
