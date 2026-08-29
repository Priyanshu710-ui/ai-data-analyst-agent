"""
agent.py

AI Data Analyst Agent
---------------------

Orchestrates the complete data-analysis pipeline:

Dataset
   ↓
Clean Data
   ↓
Profile Dataset
   ↓
Calculate Metrics
   ↓
Generate Charts
   ↓
Generate AI Insights
   ↓
Generate Report

The individual operations remain separate tools/modules so they can later
be upgraded into a true tool-calling / multi-agent architecture.
"""

from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd

from src.data_cleaning import clean_data, CleaningReport
from src.profiling import profile_dataset
from src.metrics import calculate_metrics
from src.visualization import generate_charts, save_charts
from src.insights import generate_insights
from src.report_generator import generate_report, save_report


@dataclass
class AnalysisResult:
    """Complete result returned after dataset analysis."""

    dataset_name: str

    # Original and cleaned datasets
    raw_df: pd.DataFrame
    clean_df: pd.DataFrame

    # Data-quality information
    cleaning_report: CleaningReport

    # Analysis
    profile: dict
    metrics: dict

    # Visualization
    charts: dict
    chart_paths: list = field(default_factory=list)

    # AI output
    insights_text: str = ""

    # Final report
    report_md: str = ""


class DataAnalystAgent:
    """
    Main orchestrator for the AI Data Analyst application.

    The agent executes each analysis operation in a predictable sequence
    and returns a single AnalysisResult object.
    """

    def __init__(
        self,
        model: str | None = None,
        api_key: str | None = None,
    ):
        """
        Parameters
        ----------
        model:
            Optional Groq model name.

        api_key:
            Optional Groq API key. If omitted, insights.py reads
            GROQ_API_KEY from the environment.
        """

        self.model = model
        self.api_key = api_key

    def run(
        self,
        df: pd.DataFrame,
        dataset_name: str = "dataset",
        save_outputs: bool = True,
        output_dir: str = "outputs",
    ) -> AnalysisResult:
        """
        Execute the complete analysis pipeline.

        Parameters
        ----------
        df:
            Input pandas DataFrame.

        dataset_name:
            Human-readable dataset name.

        save_outputs:
            Whether charts and reports should be written to disk.

        output_dir:
            Directory used for generated files.

        Returns
        -------
        AnalysisResult
            Complete analysis result containing cleaned data,
            profile, metrics, charts, AI insights and report.
        """

        # ---------------------------------------------------------
        # Validate input
        # ---------------------------------------------------------

        if not isinstance(df, pd.DataFrame):
            raise TypeError("df must be a pandas DataFrame.")

        if df.empty:
            raise ValueError("The uploaded dataset is empty.")

        # ---------------------------------------------------------
        # Prepare output directory
        # ---------------------------------------------------------

        if save_outputs:
            Path(output_dir).mkdir(
                parents=True,
                exist_ok=True,
            )

        # ---------------------------------------------------------
        # Step 1 — Clean data
        # ---------------------------------------------------------

        clean_df, cleaning_report = clean_data(df)

        if clean_df.empty:
            raise ValueError(
                "The dataset became empty after cleaning. "
                "Please check the uploaded data."
            )

        # ---------------------------------------------------------
        # Step 2 — Profile dataset
        # ---------------------------------------------------------

        profile = profile_dataset(clean_df)

        # ---------------------------------------------------------
        # Step 3 — Calculate metrics
        # ---------------------------------------------------------

        metrics = calculate_metrics(clean_df)

        # ---------------------------------------------------------
        # Step 4 — Generate charts
        # ---------------------------------------------------------

        charts = generate_charts(clean_df)

        if save_outputs:
            chart_paths = save_charts(
                charts,
                output_dir=output_dir,
            )
        else:
            chart_paths = []

        # ---------------------------------------------------------
        # Step 5 — Generate AI insights
        # ---------------------------------------------------------

        llm_kwargs = {}

        if self.model:
            llm_kwargs["model"] = self.model

        if self.api_key:
            llm_kwargs["api_key"] = self.api_key

        insights_text = generate_insights(
            profile=profile,
            metrics=metrics,
            cleaning_report=cleaning_report.to_dict(),
            **llm_kwargs,
        )

        # ---------------------------------------------------------
        # Step 6 — Generate Markdown report
        # ---------------------------------------------------------

        report_md = generate_report(
            dataset_name=dataset_name,
            profile=profile,
            cleaning_report=cleaning_report.to_dict(),
            metrics=metrics,
            insights_text=insights_text,
            chart_paths=chart_paths,
        )

        # ---------------------------------------------------------
        # Step 7 — Save report
        # ---------------------------------------------------------

        if save_outputs:
            save_report(
                report_md,
                output_path=str(
                    Path(output_dir) / "report.md"
                ),
            )

        # ---------------------------------------------------------
        # Return complete analysis result
        # ---------------------------------------------------------

        return AnalysisResult(
            dataset_name=dataset_name,
            raw_df=df,
            clean_df=clean_df,
            cleaning_report=cleaning_report,
            profile=profile,
            metrics=metrics,
            charts=charts,
            chart_paths=chart_paths,
            insights_text=insights_text,
            report_md=report_md,
        )