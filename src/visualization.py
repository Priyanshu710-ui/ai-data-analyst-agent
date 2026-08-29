"""
visualization.py
Automatic chart generation using Plotly.
Returns a dict of {chart_name: plotly.graph_objects.Figure} so the caller
(Streamlit app, FastAPI route, or report generator) decides how to render
or export them.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def generate_charts(df: pd.DataFrame, max_categorical_bars: int = 15) -> dict:
    """
    Auto-generate a sensible set of charts based on the dataset's structure:
      - Histogram for each numeric column
      - Bar chart for each low-cardinality categorical column
      - Correlation heatmap (if 2+ numeric columns)
      - Line chart if a datetime-like column is detected
    """
    charts = {}
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    categorical_cols = df.select_dtypes(exclude="number").columns.tolist()
    datetime_col = _detect_datetime_column(df)

    # Histograms for numeric columns (cap at 6 to keep things manageable)
    for col in numeric_cols[:6]:
        fig = px.histogram(df, x=col, title=f"Distribution of {col}", nbins=30)
        charts[f"histogram_{col}"] = fig

    # Bar charts for low-cardinality categorical columns
    for col in categorical_cols:
        n_unique = df[col].nunique()
        if 1 < n_unique <= max_categorical_bars:
            counts = df[col].value_counts().reset_index()
            counts.columns = [col, "count"]
            fig = px.bar(counts, x=col, y="count", title=f"Count by {col}")
            charts[f"bar_{col}"] = fig

    # Correlation heatmap
    if len(numeric_cols) > 1:
        corr = df[numeric_cols].corr(numeric_only=True).round(2)
        fig = go.Figure(
            data=go.Heatmap(
                z=corr.values,
                x=corr.columns,
                y=corr.columns,
                colorscale="RdBu",
                zmid=0,
                text=corr.values,
                texttemplate="%{text}",
            )
        )
        fig.update_layout(title="Correlation Heatmap")
        charts["correlation_heatmap"] = fig

    # Time series line chart, if a date-like column and numeric columns exist
    if datetime_col and numeric_cols:
        trend_df = df[[datetime_col] + numeric_cols[:3]].dropna()
        trend_df = trend_df.sort_values(by=datetime_col)
        fig = px.line(
            trend_df,
            x=datetime_col,
            y=numeric_cols[:3],
            title=f"Trend over {datetime_col}",
        )
        charts["trend_over_time"] = fig

    return charts


def save_charts(charts: dict, output_dir: str = "outputs") -> list[str]:
    """
    Save each chart as a standalone HTML file (interactive) in output_dir.
    Returns the list of file paths written.
    """
    import os

    os.makedirs(output_dir, exist_ok=True)
    paths = []
    for name, fig in charts.items():
        path = os.path.join(output_dir, f"{name}.html")
        fig.write_html(path)
        paths.append(path)
    return paths


def _detect_datetime_column(df: pd.DataFrame) -> str | None:
    """Best-effort detection of a datetime column by dtype or column name."""
    for col in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            return col

    for col in df.columns:
        if any(keyword in col.lower() for keyword in ("date", "time", "created", "updated")):
            try:
                pd.to_datetime(df[col], errors="raise")
                return col
            except (ValueError, TypeError):
                continue
    return None
