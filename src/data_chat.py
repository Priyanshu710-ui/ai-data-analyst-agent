"""
data_chat.py

Natural-language questions over a pandas DataFrame.

Python performs the calculations.
Groq explains the calculated results.
The context sent to Groq is intentionally compact
to stay within API token limits.
"""

import json
import os

import pandas as pd
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

DEFAULT_MODEL = os.getenv(
    "LLM_MODEL",
    "openai/gpt-oss-120b",
)


SYSTEM_PROMPT = """
You are an expert data analyst.

Answer the user's question using ONLY the computed
dataset information provided.

Rules:
- Never invent numbers.
- Never guess.
- Use the calculated grouped results when available.
- Clearly state the answer and supporting numbers.
- Mention relevant column names.
- Keep the response concise.
- Use Markdown.
- Correlation does not prove causation.
"""


def answer_dataset_question(
    df: pd.DataFrame,
    question: str,
    model: str = DEFAULT_MODEL,
    api_key: str | None = None,
) -> str:

    if not question or not question.strip():
        return "⚠️ Please enter a question."

    api_key = api_key or os.getenv("GROQ_API_KEY")

    if not api_key:
        return (
            "⚠️ `GROQ_API_KEY` was not found. "
            "Add your Groq API key to `.env`."
        )

    if df is None or df.empty:
        return "⚠️ The dataset is empty."

    try:

        context = _build_compact_context(
            df,
            question,
        )

        client = Groq(
            api_key=api_key
        )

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
                        f"Question:\n{question}\n\n"
                        "Computed dataset results:\n"
                        f"{json.dumps(context, indent=2, default=str)}"
                    ),
                },
            ],
            max_completion_tokens=500,
            temperature=0.1,
        )

        answer = response.choices[0].message.content

        if not answer:
            return "⚠️ No answer was generated."

        return answer.strip()

    except Exception as exc:

        return (
            "⚠️ **Unable to answer the question.**\n\n"
            f"`{type(exc).__name__}: {exc}`"
        )


def _build_compact_context(
    df: pd.DataFrame,
    question: str,
) -> dict:
    """
    Build a small analytical context.

    Instead of sending every possible aggregation,
    only useful summaries and compact grouped results
    are sent to the LLM.
    """

    context = {
        "dataset": {
            "rows": int(len(df)),
            "columns": list(df.columns),
        },
        "overall": {},
        "grouped": {},
        "correlations": {},
    }

    numeric_columns = list(
        df.select_dtypes(
            include="number"
        ).columns
    )

    categorical_columns = list(
        df.select_dtypes(
            include=["object", "category"]
        ).columns
    )

    # -----------------------------------------------------
    # Overall numerical statistics
    # -----------------------------------------------------

    for column in numeric_columns:

        series = pd.to_numeric(
            df[column],
            errors="coerce",
        ).dropna()

        if series.empty:
            continue

        context["overall"][column] = {
            "sum": round(float(series.sum()), 2),
            "mean": round(float(series.mean()), 2),
            "median": round(float(series.median()), 2),
            "min": round(float(series.min()), 2),
            "max": round(float(series.max()), 2),
        }

    # -----------------------------------------------------
    # Grouped analysis
    # -----------------------------------------------------

    #
    # Keep ONLY compact sum + mean.
    #
    # This is enough for questions such as:
    #
    # Which region generated the most revenue?
    # Which category has the highest profit?
    # Which segment has the highest average rating?
    #

    for category in categorical_columns:

        # Ignore extremely high-cardinality columns.
        if df[category].nunique(dropna=True) > 20:
            continue

        category_results = {}

        for numeric in numeric_columns:

            try:

                grouped = (
                    df.groupby(
                        category,
                        dropna=False,
                    )[numeric]
                    .agg(["sum", "mean"])
                    .round(2)
                )

                # Keep at most 10 groups.
                grouped = grouped.head(10)

                values = {}

                for index, row in grouped.iterrows():

                    key = (
                        "Missing"
                        if pd.isna(index)
                        else str(index)
                    )

                    values[key] = {
                        "sum": _safe_number(
                            row["sum"]
                        ),
                        "mean": _safe_number(
                            row["mean"]
                        ),
                    }

                category_results[numeric] = values

            except Exception:
                continue

        if category_results:

            context["grouped"][category] = (
                category_results
            )

    # -----------------------------------------------------
    # Correlations
    # -----------------------------------------------------

    if len(numeric_columns) >= 2:

        corr = (
            df[numeric_columns]
            .corr()
            .round(3)
        )

        # Only keep meaningful correlations.
        compact_corr = {}

        for col1 in numeric_columns:

            for col2 in numeric_columns:

                if col1 >= col2:
                    continue

                value = corr.loc[col1, col2]

                if pd.isna(value):
                    continue

                if abs(value) >= 0.20:

                    compact_corr[
                        f"{col1} vs {col2}"
                    ] = float(value)

        context["correlations"] = compact_corr

    return context


def _safe_number(value):

    try:

        if pd.isna(value):
            return None

        value = float(value)

        if value.is_integer():
            return int(value)

        return round(value, 2)

    except Exception:

        return str(value)