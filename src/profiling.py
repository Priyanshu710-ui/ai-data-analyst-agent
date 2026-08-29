"""
profiling.py
Automatic data profiling: types, nulls, uniques, sample values.
"""

import pandas as pd


def profile_dataset(df: pd.DataFrame) -> dict:
    """
    Build a profile of the dataset: shape, column types, null %, unique
    counts, and a small sample of values per column.
    """
    profile = {
        "n_rows": len(df),
        "n_columns": len(df.columns),
        "columns": [],
    }

    for col in df.columns:
        series = df[col]
        col_profile = {
            "name": col,
            "dtype": str(series.dtype),
            "null_count": int(series.isna().sum()),
            "null_pct": round(float(series.isna().mean()) * 100, 2),
            "n_unique": int(series.nunique()),
            "sample_values": series.dropna().unique()[:5].tolist(),
        }

        if pd.api.types.is_numeric_dtype(series):
            col_profile.update(
                {
                    "min": _safe_float(series.min()),
                    "max": _safe_float(series.max()),
                    "mean": _safe_float(series.mean()),
                }
            )

        profile["columns"].append(col_profile)

    return profile


def _safe_float(value):
    try:
        return round(float(value), 4)
    except (TypeError, ValueError):
        return None
