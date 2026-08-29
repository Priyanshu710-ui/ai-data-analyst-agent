"""
verified_analysis.py

Programmatic analysis tools used to produce verified results
for natural-language dataset questions.

All numerical results are calculated by Pandas.
The LLM is only responsible for interpreting/explaining them.
"""

from __future__ import annotations

import pandas as pd


def verify_group_comparison(
    df: pd.DataFrame,
    category_column: str,
    value_column: str,
    operation: str = "sum",
) -> dict:
    """
    Calculate a verified grouped comparison.

    Example:
        region -> revenue -> sum

    Returns the complete breakdown plus the winning group.
    """

    if category_column not in df.columns:
        raise ValueError(
            f"Column '{category_column}' does not exist."
        )

    if value_column not in df.columns:
        raise ValueError(
            f"Column '{value_column}' does not exist."
        )

    if operation not in {
        "sum",
        "mean",
        "median",
        "count",
        "min",
        "max",
    }:
        raise ValueError(
            f"Unsupported operation: {operation}"
        )

    working_df = df[
        [category_column, value_column]
    ].copy()

    working_df[value_column] = pd.to_numeric(
        working_df[value_column],
        errors="coerce",
    )

    working_df = working_df.dropna(
        subset=[value_column]
    )

    grouped = (
        working_df
        .groupby(
            category_column,
            dropna=False,
        )[value_column]
        .agg(operation)
        .sort_values(
            ascending=False
        )
    )

    breakdown = {
        str(index): round(float(value), 2)
        for index, value in grouped.items()
    }

    if grouped.empty:
        return {
            "verified": False,
            "category_column": category_column,
            "value_column": value_column,
            "operation": operation,
            "breakdown": {},
            "winner": None,
            "winner_value": None,
        }

    winner = str(grouped.index[0])
    winner_value = round(
        float(grouped.iloc[0]),
        2,
    )

    return {
        "verified": True,
        "category_column": category_column,
        "value_column": value_column,
        "operation": operation,
        "breakdown": breakdown,
        "winner": winner,
        "winner_value": winner_value,
    }


def verify_average(
    df: pd.DataFrame,
    column: str,
) -> dict:
    """
    Calculate an exact verified average.
    """

    if column not in df.columns:
        raise ValueError(
            f"Column '{column}' does not exist."
        )

    series = pd.to_numeric(
        df[column],
        errors="coerce",
    ).dropna()

    if series.empty:
        return {
            "verified": False,
            "column": column,
            "mean": None,
            "count": 0,
        }

    return {
        "verified": True,
        "column": column,
        "mean": round(
            float(series.mean()),
            2,
        ),
        "count": int(series.count()),
    }


def verify_correlation(
    df: pd.DataFrame,
    column_a: str,
    column_b: str,
) -> dict:
    """
    Calculate Pearson correlation between two numeric columns.
    """

    if column_a not in df.columns:
        raise ValueError(
            f"Column '{column_a}' does not exist."
        )

    if column_b not in df.columns:
        raise ValueError(
            f"Column '{column_b}' does not exist."
        )

    working_df = df[
        [column_a, column_b]
    ].copy()

    working_df[column_a] = pd.to_numeric(
        working_df[column_a],
        errors="coerce",
    )

    working_df[column_b] = pd.to_numeric(
        working_df[column_b],
        errors="coerce",
    )

    working_df = working_df.dropna()

    if len(working_df) < 2:
        return {
            "verified": False,
            "column_a": column_a,
            "column_b": column_b,
            "correlation": None,
        }

    correlation = working_df[
        column_a
    ].corr(
        working_df[column_b]
    )

    return {
        "verified": True,
        "column_a": column_a,
        "column_b": column_b,
        "correlation": round(
            float(correlation),
            3,
        ),
        "rows_used": int(
            len(working_df)
        ),
    }