"""Load and validate business datasets (CSV / Excel)."""

from __future__ import annotations

from typing import Optional, Tuple

import pandas as pd

SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xls"}


def _extension(filename: str) -> str:
    name = filename.lower()
    for ext in SUPPORTED_EXTENSIONS:
        if name.endswith(ext):
            return ext
    return ""


def load_uploaded_file(
    uploaded_file,
) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
    """
    Load an uploaded Streamlit file into a DataFrame.

    Returns (dataframe, error_message). On success error_message is None.
    """
    if uploaded_file is None:
        return None, None

    if uploaded_file.size == 0:
        return None, "The uploaded file is empty. Please upload a valid dataset."

    ext = _extension(uploaded_file.name)
    if not ext:
        return None, (
            "Unsupported file type. Please upload a CSV (.csv) or Excel "
            "(.xlsx, .xls) file."
        )

    try:
        if ext == ".csv":
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file, engine="openpyxl")
    except Exception as exc:
        return None, f"Failed to read file: {exc}"

    if df is None or df.empty:
        return None, "The dataset contains no rows. Please upload data with records."

    if len(df.columns) == 0:
        return None, "The dataset has no columns."

    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    return df, None


def load_sample_dataset(path: str) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
    """Load a dataset from disk (for demos / tests)."""
    try:
        if path.lower().endswith(".csv"):
            df = pd.read_csv(path)
        else:
            df = pd.read_excel(path, engine="openpyxl")
    except Exception as exc:
        return None, str(exc)
    if df.empty:
        return None, "Sample dataset is empty."
    df.columns = [str(c).strip() for c in df.columns]
    return df, None
