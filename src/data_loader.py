"""
data_loader.py
Loads a dataset (CSV or Excel) into a pandas DataFrame.
"""

from pathlib import Path
import pandas as pd


SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xls", ".tsv"}


def load_dataset(file_path: str | Path) -> pd.DataFrame:
    """
    Load a dataset from disk into a pandas DataFrame.

    Args:
        file_path: Path to a .csv, .tsv, .xlsx, or .xls file.

    Returns:
        A pandas DataFrame containing the raw (uncleaned) data.
    """
    file_path = Path(file_path)
    suffix = file_path.suffix.lower()

    if suffix not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '{suffix}'. Supported: {SUPPORTED_EXTENSIONS}"
        )

    if suffix == ".csv":
        df = pd.read_csv(file_path)
    elif suffix == ".tsv":
        df = pd.read_csv(file_path, sep="\t")
    else:  # .xlsx / .xls
        df = pd.read_excel(file_path)

    if df.empty:
        raise ValueError("The uploaded dataset is empty.")

    return df


def load_dataset_from_buffer(buffer, filename: str) -> pd.DataFrame:
    """
    Load a dataset from an in-memory file-like object (e.g. Streamlit
    file_uploader or a FastAPI UploadFile buffer).

    Args:
        buffer: A file-like object.
        filename: Original filename, used to infer the format.
    """
    suffix = Path(filename).suffix.lower()

    if suffix not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '{suffix}'. Supported: {SUPPORTED_EXTENSIONS}"
        )

    if suffix == ".csv":
        return pd.read_csv(buffer)
    if suffix == ".tsv":
        return pd.read_csv(buffer, sep="\t")
    return pd.read_excel(buffer)
