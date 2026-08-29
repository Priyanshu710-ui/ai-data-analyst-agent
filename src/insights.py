"""
insights.py

Uses the Groq API to turn the profile/metrics/cleaning summary
into a plain-English analysis: key findings, anomalies, and suggestions.

The app falls back to a rule-based summary if no Groq API key is configured.
"""

import json
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Groq model can be changed from .env using LLM_MODEL.
DEFAULT_MODEL = os.getenv("LLM_MODEL", "llama-3.3-70b-versatile")

SYSTEM_PROMPT = """You are an expert data analyst.

You will be given a JSON summary of a dataset containing:
- dataset profile
- data cleaning information
- calculated statistics and metrics

Write a clear, concise analysis for a business audience.

Cover these sections:

1. **Overview**
   Explain what the dataset appears to represent in 1-2 sentences.

2. **Data Quality**
   Mention notable issues such as:
   - missing values
   - duplicates
   - outliers
   - columns dropped
   - data cleaning performed

3. **Key Findings**
   Provide 3-5 specific findings based ONLY on the supplied data.
   Reference actual column names and numbers whenever possible.

4. **Recommendations**
   Give 2-3 practical next steps or things worth investigating.

IMPORTANT RULES:
- Do not invent facts.
- Do not make up numbers.
- Do not claim a correlation unless the supplied metrics support it.
- Use the actual column names from the dataset.
- Keep the response under 350 words.
- Use Markdown formatting.
"""


def generate_insights(
    profile: dict,
    metrics: dict,
    cleaning_report: dict,
    model: str = DEFAULT_MODEL,
    api_key: str | None = None,
) -> str:
    """
    Generate an LLM-powered analysis using Groq.

    If GROQ_API_KEY is not configured, the function falls back
    to a rule-based summary so the application can still run.
    """

    api_key = api_key or os.getenv("GROQ_API_KEY")

    if not api_key:
        return _fallback_summary(profile, metrics, cleaning_report)

    try:
        client = Groq(api_key=api_key)

        payload = {
            "profile": _trim_profile(profile),
            "metrics": _trim_metrics(metrics),
            "cleaning_report": cleaning_report,
        }

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": (
                        "Here is the computed dataset summary. "
                        "Analyze it carefully and do not invent information:\n\n"
                        f"{json.dumps(payload, default=str, indent=2)}"
                    ),
                },
            ],
            max_completion_tokens=1000,
            temperature=0.2,
        )

        content = response.choices[0].message.content

        if content:
            return content.strip()

        return _fallback_summary(profile, metrics, cleaning_report)

    except Exception as exc:
        # Keep the application usable even if the LLM request fails.
        fallback = _fallback_summary(
            profile,
            metrics,
            cleaning_report,
        )

        return (
            f"> ⚠️ **Groq analysis unavailable:** "
            f"`{type(exc).__name__}`\n\n"
            f"{fallback}"
        )


def _trim_profile(profile: dict, max_columns: int = 25) -> dict:
    """
    Avoid sending excessively large dataset profiles to the LLM.
    """

    trimmed = dict(profile)

    columns = profile.get("columns", [])

    trimmed["columns"] = columns[:max_columns]

    if len(columns) > max_columns:
        trimmed["columns_truncated"] = (
            f"{len(columns) - max_columns} additional columns omitted "
            "from the LLM prompt."
        )

    return trimmed


def _trim_metrics(
    metrics: dict,
    max_categorical_cols: int = 10,
) -> dict:
    """
    Keep the metrics payload reasonably small.
    """

    trimmed = dict(metrics)

    cat_summary = metrics.get("categorical_summary", {})

    trimmed["categorical_summary"] = dict(
        list(cat_summary.items())[:max_categorical_cols]
    )

    return trimmed


def _fallback_summary(
    profile: dict,
    metrics: dict,
    cleaning_report: dict,
) -> str:
    """
    Rule-based summary used when the Groq API key isn't available
    or an API request fails.
    """

    n_rows = profile.get("n_rows", 0)
    n_columns = profile.get("n_columns", 0)

    columns = profile.get("columns", [])

    lines = [
        "## Overview",
        (
            f"Dataset has **{n_rows} rows** and "
            f"**{n_columns} columns**."
        ),
        "",
        "## Data Quality",
        (
            f"- Duplicates removed: "
            f"{cleaning_report.get('duplicates_removed', 0)}"
        ),
        (
            f"- Columns dropped due to missing values: "
            f"{cleaning_report.get('columns_dropped') or 'None'}"
        ),
        (
            "- Columns with missing values after cleaning: "
            f"{list(cleaning_report.get('missing_value_summary', {}).keys()) or 'None'}"
        ),
        "",
        "## Key Findings",
    ]

    # Correlation information
    corr = metrics.get("correlations", {})

    if corr:
        lines.append(
            "- Numeric relationships are available in the "
            "correlation analysis and heatmap."
        )

    # Column-level information
    for col in columns[:5]:
        lines.append(
            f"- `{col.get('name', 'Unknown')}` "
            f"({col.get('dtype', 'unknown')}): "
            f"{col.get('n_unique', 'N/A')} unique values, "
            f"{col.get('null_pct', 'N/A')}% missing."
        )

    lines += [
        "",
        "## Recommendations",
        "- Review flagged outliers before modeling or forecasting.",
        "- Investigate strong correlations between numerical variables.",
        "- Use the generated charts to identify important trends and patterns.",
    ]

    return "\n".join(lines)