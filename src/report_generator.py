"""
report_generator.py
Combines profiling, cleaning, metrics, and insights into a single
Markdown report.
"""

from datetime import datetime
import os

import pandas as pd


def generate_report(
    dataset_name: str,
    profile: dict,
    cleaning_report: dict,
    metrics: dict,
    insights_text: str,
    chart_paths: list[str] | None = None,
) -> str:
    """
    Build a Markdown report string summarizing the full analysis.
    """
    chart_paths = chart_paths or []
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines = [
        f"# 📊 Data Analysis Report: {dataset_name}",
        f"_Generated {generated_at}_",
        "",
        "## Dataset Snapshot",
        f"- Rows: **{profile['n_rows']}**",
        f"- Columns: **{profile['n_columns']}**",
        f"- Original shape: {cleaning_report['original_shape']} → "
        f"Final shape: {cleaning_report['final_shape']}",
        f"- Duplicates removed: {cleaning_report['duplicates_removed']}",
        "",
        "## Column Profile",
        "| Column | Type | Nulls | % Null | Unique |",
        "|---|---|---|---|---|",
    ]

    for col in profile["columns"]:
        lines.append(
            f"| {col['name']} | {col['dtype']} | {col['null_count']} | "
            f"{col['null_pct']}% | {col['n_unique']} |"
        )

    lines += ["", "## AI-Generated Insights", "", insights_text, ""]

    if chart_paths:
        lines.append("## Charts")
        for path in chart_paths:
            name = os.path.basename(path)
            lines.append(f"- `{name}`")

    return "\n".join(lines)


def save_report(report_md: str, output_path: str = "outputs/report.md") -> str:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report_md)
    return output_path
