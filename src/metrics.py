"""
metrics.py
Statistical analysis: descriptive stats and correlations.
"""

import pandas as pd


def calculate_metrics(df: pd.DataFrame) -> dict:
    """
    Compute descriptive statistics and correlation matrix for numeric columns.
    """
    numeric_df = df.select_dtypes(include="number")

    metrics = {
        "descriptive_stats": {},
        "correlations": {},
        "categorical_summary": {},
    }

    if not numeric_df.empty:
        desc = numeric_df.describe().round(3)
        metrics["descriptive_stats"] = desc.to_dict()

        if numeric_df.shape[1] > 1:
            corr = numeric_df.corr(numeric_only=True).round(3)
            metrics["correlations"] = corr.to_dict()

    categorical_df = df.select_dtypes(exclude="number")
    for col in categorical_df.columns:
        top_values = df[col].value_counts().head(5)
        metrics["categorical_summary"][col] = top_values.to_dict()

    return metrics


def top_correlated_pairs(df: pd.DataFrame, n: int = 5) -> list[tuple[str, str, float]]:
    """
    Return the top N most strongly correlated numeric column pairs
    (by absolute correlation value), excluding self-correlations.
    """
    numeric_df = df.select_dtypes(include="number")
    if numeric_df.shape[1] < 2:
        return []

    corr = numeric_df.corr(numeric_only=True)
    pairs = []
    cols = corr.columns
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            value = corr.iloc[i, j]
            if pd.notna(value):
                pairs.append((cols[i], cols[j], round(float(value), 3)))

    pairs.sort(key=lambda x: abs(x[2]), reverse=True)
    return pairs[:n]
