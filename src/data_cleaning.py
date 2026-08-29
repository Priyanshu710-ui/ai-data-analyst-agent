"""
data_cleaning.py
Basic automated data-quality checks and cleaning.
"""

from dataclasses import dataclass, field
import pandas as pd


@dataclass
class CleaningReport:
    original_shape: tuple
    final_shape: tuple
    duplicates_removed: int
    columns_dropped: list = field(default_factory=list)
    missing_value_summary: dict = field(default_factory=dict)
    outlier_summary: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "original_shape": self.original_shape,
            "final_shape": self.final_shape,
            "duplicates_removed": self.duplicates_removed,
            "columns_dropped": self.columns_dropped,
            "missing_value_summary": self.missing_value_summary,
            "outlier_summary": self.outlier_summary,
        }


def clean_data(
    df: pd.DataFrame,
    drop_high_null_threshold: float = 0.6,
    fill_numeric_with: str = "median",
    fill_categorical_with: str = "mode",
) -> tuple[pd.DataFrame, CleaningReport]:
    """
    Run standard cleaning steps on a DataFrame:
      1. Drop exact duplicate rows
      2. Drop columns that are mostly null (> threshold)
      3. Fill remaining missing values (median for numeric, mode for categorical)
      4. Flag outliers (via IQR) without removing them

    Returns:
        (cleaned_df, CleaningReport)
    """
    original_shape = df.shape
    df = df.copy()

    # 1. Remove duplicates
    n_before = len(df)
    df = df.drop_duplicates()
    duplicates_removed = n_before - len(df)

    # 2. Drop columns with too many missing values
    null_fraction = df.isna().mean()
    columns_dropped = null_fraction[null_fraction > drop_high_null_threshold].index.tolist()
    df = df.drop(columns=columns_dropped)

    # Missing value summary (before filling)
    missing_value_summary = (
        df.isna().sum()[df.isna().sum() > 0].to_dict()
    )

    # 3. Fill missing values
    for col in df.columns:
        if df[col].isna().sum() == 0:
            continue
        if pd.api.types.is_numeric_dtype(df[col]):
            fill_value = df[col].median() if fill_numeric_with == "median" else df[col].mean()
            df[col] = df[col].fillna(fill_value)
        else:
            mode = df[col].mode()
            fill_value = mode.iloc[0] if not mode.empty else "Unknown"
            df[col] = df[col].fillna(fill_value)

    # 4. Outlier detection (IQR method) — flagged, not removed
    outlier_summary = {}
    numeric_cols = df.select_dtypes(include="number").columns
    for col in numeric_cols:
        q1, q3 = df[col].quantile(0.25), df[col].quantile(0.75)
        iqr = q3 - q1
        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        outliers = df[(df[col] < lower) | (df[col] > upper)]
        if len(outliers) > 0:
            outlier_summary[col] = len(outliers)

    report = CleaningReport(
        original_shape=original_shape,
        final_shape=df.shape,
        duplicates_removed=duplicates_removed,
        columns_dropped=columns_dropped,
        missing_value_summary=missing_value_summary,
        outlier_summary=outlier_summary,
    )

    return df, report
