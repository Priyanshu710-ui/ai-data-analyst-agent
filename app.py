"""
app.py

AI Data Analyst Agent - Streamlit Dashboard

Run:
    streamlit run app.py
"""

import os
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from src.data_loader import load_dataset_from_buffer
from src.agent import DataAnalystAgent
from src.data_chat import answer_dataset_question
from src.verified_analysis import (
    verify_group_comparison,
    verify_average,
)


# =========================================================
# CONFIGURATION
# =========================================================

load_dotenv()

st.set_page_config(
    page_title="AI Data Analyst Agent",
    page_icon="🤖",
    layout="wide",
)

# =========================================================
# UI ONLY — PREMIUM DASHBOARD STYLING
# =========================================================

st.markdown(
    """
    <style>

    /* Hide the default Streamlit sidebar */
    section[data-testid="stSidebar"] {
        display: none !important;
    }

    /* Hide sidebar collapse/open controls */
    [data-testid="collapsedControl"] {
        display: none !important;
    }

    /* Give the application the full browser width */
    .block-container {
        max-width: 1500px !important;
        padding-top: 2rem !important;
        padding-left: 3rem !important;
        padding-right: 3rem !important;
        padding-bottom: 4rem !important;
    }

    /* Cleaner application background */
    .stApp {
        background:
            radial-gradient(
                circle at 10% 0%,
                rgba(99, 102, 241, 0.10),
                transparent 28%
            ),
            radial-gradient(
                circle at 90% 10%,
                rgba(14, 165, 233, 0.08),
                transparent 28%
            );
    }

    /* Cleaner top header */
    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* Premium metric cards */
    [data-testid="stMetric"] {
        background: rgba(25, 29, 39, 0.78);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 18px 20px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }

    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        border-color: rgba(129, 140, 248, 0.35);
    }

    /* Buttons */
    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        min-height: 42px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }

    .stButton > button:hover {
        transform: translateY(-1px);
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        border-radius: 14px;
    }

    /* Tabs */
    button[data-baseweb="tab"] {
        font-weight: 600;
        font-size: 14px;
    }

    /* Dataframes */
    [data-testid="stDataFrame"] {
        border-radius: 14px;
        overflow: hidden;
    }

    /* Expanders */
    [data-testid="stExpander"] {
        border-radius: 12px;
    }

    /* Dividers */
    hr {
        border-color: rgba(255, 255, 255, 0.08);
    }

    /* Remove Streamlit branding/footer */
    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL = os.getenv(
    "LLM_MODEL",
    "openai/gpt-oss-120b",
)


# =========================================================
# SESSION STATE
# =========================================================

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "question" not in st.session_state:
    st.session_state.question = ""


# =========================================================
# HEADER
# =========================================================

st.title("🤖 AI Data Analyst Agent")

st.caption(
    "Upload a dataset and let AI clean, profile, analyze, "
    "visualize, and explain your data automatically."
)


# =========================================================
# DATASET UPLOAD
# =========================================================

uploaded_file = st.file_uploader(
    "📂 Upload a dataset",
    type=[
        "csv",
        "tsv",
        "xlsx",
        "xls",
    ],
    help="Upload a CSV, TSV, or Excel dataset.",
)

use_sample = st.button(
    "🧪 Try Sample Dataset",
    use_container_width=True,
)

if use_sample:

    uploaded_file = (
        "sample_data/sample_sales.csv"
    )


# =========================================================
# LANDING PAGE
# =========================================================

if uploaded_file is None:

    st.info(
        "👆 Upload a CSV/Excel dataset or click "
        "**Try Sample Dataset** to get started."
    )

    st.markdown("---")

    st.header(
        "✨ What this AI Analyst can do"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.markdown(
            """
            ### 🧹 Clean

            Detect duplicates,
            missing values,
            and outliers.
            """
        )

    with col2:

        st.markdown(
            """
            ### 🔍 Profile

            Automatically understand
            columns, types, and data.
            """
        )

    with col3:

        st.markdown(
            """
            ### 📊 Analyze

            Calculate statistics,
            correlations, and metrics.
            """
        )

    with col4:

        st.markdown(
            """
            ### 🧠 Explain

            Generate AI-powered
            findings and recommendations.
            """
        )

    st.markdown("---")

    st.markdown(
        """
        ### 🚀 Built for real data analysis

        **Upload → Clean → Analyze → Visualize → Ask → Verify → Report**
        """
    )

    st.stop()


# =========================================================
# LOAD DATASET
# =========================================================

try:

    with st.spinner("📂 Loading dataset..."):

        if isinstance(uploaded_file, str):

            df = pd.read_csv(
                uploaded_file
            )

            dataset_name = Path(
                uploaded_file
            ).name

        else:

            df = load_dataset_from_buffer(
                uploaded_file,
                uploaded_file.name,
            )

            dataset_name = uploaded_file.name

except Exception as exc:

    st.error(
        f"❌ Could not load dataset: {exc}"
    )

    st.stop()


# =========================================================
# DATASET PREVIEW
# =========================================================

st.header("📊 Dataset Preview")

metric1, metric2, metric3, metric4 = st.columns(4)

with metric1:

    st.metric(
        "Rows",
        f"{len(df):,}",
    )

with metric2:

    st.metric(
        "Columns",
        f"{len(df.columns):,}",
    )

with metric3:

    st.metric(
        "Missing Cells",
        f"{int(df.isna().sum().sum()):,}",
    )

with metric4:

    st.metric(
        "Duplicate Rows",
        f"{int(df.duplicated().sum()):,}",
    )

st.dataframe(
    df.head(20),
    use_container_width=True,
)


# =========================================================
# DATASET INFORMATION
# =========================================================

with st.expander(
    "🔎 View Dataset Information"
):

    info_col1, info_col2 = st.columns(2)

    with info_col1:

        st.markdown(
            "**Columns**"
        )

        st.write(
            list(df.columns)
        )

    with info_col2:

        st.markdown(
            "**Data Types**"
        )

        dtype_df = pd.DataFrame(
            {
                "Column": df.columns,
                "Data Type": [
                    str(dtype)
                    for dtype in df.dtypes
                ],
            }
        )

        st.dataframe(
            dtype_df,
            use_container_width=True,
            hide_index=True,
        )


# =========================================================
# RUN ANALYSIS
# =========================================================

st.markdown("---")

run_analysis = st.button(
    "🚀 Run Full AI Analysis",
    type="primary",
    use_container_width=True,
)


if run_analysis:

    try:

        agent = DataAnalystAgent(
            model=MODEL,
            api_key=GROQ_API_KEY,
        )

        with st.spinner(
            "🤖 AI Agent is cleaning, analyzing, "
            "and generating insights..."
        ):

            result = agent.run(
                df,
                dataset_name=dataset_name,
                save_outputs=True,
            )

        st.session_state.analysis_result = result

        st.success(
            "🎉 Analysis complete!"
        )

    except Exception as exc:

        st.error(
            f"❌ Analysis failed: {exc}"
        )

        st.exception(exc)

        st.stop()


# =========================================================
# GET ANALYSIS RESULT
# =========================================================

result = st.session_state.analysis_result


if result is None:

    st.info(
        "👆 Click **Run Full AI Analysis** "
        "to generate the dashboard."
    )

    st.stop()


# =========================================================
# EXECUTIVE DASHBOARD
# =========================================================

st.markdown("---")

st.header(
    "📊 Executive Dashboard"
)

st.caption(
    f"Analysis of **{dataset_name}** "
    "after automated data cleaning."
)


dashboard_df = result.clean_df


# =========================================================
# KPI CALCULATIONS
# =========================================================

total_revenue = None

if "revenue" in dashboard_df.columns:

    total_revenue = float(
        dashboard_df["revenue"].sum()
    )


total_profit = None

if "profit" in dashboard_df.columns:

    total_profit = float(
        dashboard_df["profit"].sum()
    )


total_orders = len(
    dashboard_df
)


avg_rating = None

if "customer_rating" in dashboard_df.columns:

    avg_rating = float(
        dashboard_df[
            "customer_rating"
        ].mean()
    )


# =========================================================
# KPI CARDS
# =========================================================

kpi1, kpi2, kpi3, kpi4 = st.columns(4)


with kpi1:

    if total_revenue is not None:

        st.metric(
            "💰 Total Revenue",
            f"{total_revenue:,.2f}",
        )

    else:

        st.metric(
            "💰 Total Revenue",
            "N/A",
        )


with kpi2:

    if total_profit is not None:

        st.metric(
            "📈 Total Profit",
            f"{total_profit:,.2f}",
        )

    else:

        st.metric(
            "📈 Total Profit",
            "N/A",
        )


with kpi3:

    st.metric(
        "📦 Total Orders",
        f"{total_orders:,}",
    )


with kpi4:

    if avg_rating is not None:

        st.metric(
            "⭐ Avg Customer Rating",
            f"{avg_rating:.2f} / 5",
        )

    else:

        st.metric(
            "⭐ Avg Customer Rating",
            "N/A",
        )


# =========================================================
# DASHBOARD CHARTS
# =========================================================

chart_col1, chart_col2 = st.columns(2)


# =========================================================
# REVENUE BY REGION
# =========================================================

with chart_col1:

    st.subheader(
        "📍 Revenue by Region"
    )

    if (
        "region" in dashboard_df.columns
        and "revenue" in dashboard_df.columns
    ):

        region_revenue = (
            dashboard_df
            .groupby("region")["revenue"]
            .sum()
            .sort_values(
                ascending=False
            )
        )

        st.bar_chart(
            region_revenue,
            use_container_width=True,
        )

    else:

        st.info(
            "Region/revenue columns "
            "are not available."
        )


# =========================================================
# REVENUE BY CATEGORY
# =========================================================

with chart_col2:

    st.subheader(
        "🛍️ Revenue by Category"
    )

    if (
        "product_category"
        in dashboard_df.columns
        and "revenue"
        in dashboard_df.columns
    ):

        category_revenue = (
            dashboard_df
            .groupby(
                "product_category"
            )["revenue"]
            .sum()
            .sort_values(
                ascending=False
            )
        )

        st.bar_chart(
            category_revenue,
            use_container_width=True,
        )

    else:

        st.info(
            "Category/revenue columns "
            "are not available."
        )


# =========================================================
# PROFIT BY CUSTOMER SEGMENT
# =========================================================

if (
    "customer_segment"
    in dashboard_df.columns
    and "profit"
    in dashboard_df.columns
):

    st.subheader(
        "👥 Average Profit by Customer Segment"
    )

    segment_profit = (
        dashboard_df
        .groupby(
            "customer_segment"
        )["profit"]
        .mean()
        .sort_values(
            ascending=False
        )
    )

    st.bar_chart(
        segment_profit,
        use_container_width=True,
    )


# =========================================================
# QUICK BUSINESS SUMMARY
# =========================================================

st.markdown("---")

st.subheader(
    "⚡ Quick Business Summary"
)

summary1, summary2, summary3 = st.columns(3)


# =========================================================
# TOP REGION
# =========================================================

with summary1:

    if (
        "region" in dashboard_df.columns
        and "revenue" in dashboard_df.columns
    ):

        region_revenue = (
            dashboard_df
            .groupby("region")["revenue"]
            .sum()
            .sort_values(
                ascending=False
            )
        )

        top_region = (
            region_revenue.index[0]
        )

        top_region_revenue = (
            region_revenue.iloc[0]
        )

        st.info(
            f"""
🏆 **Top Revenue Region**

### {top_region}

Revenue: **{top_region_revenue:,.2f}**
"""
        )


# =========================================================
# TOP CATEGORY
# =========================================================

with summary2:

    if (
        "product_category"
        in dashboard_df.columns
        and "revenue"
        in dashboard_df.columns
    ):

        category_revenue = (
            dashboard_df
            .groupby(
                "product_category"
            )["revenue"]
            .sum()
            .sort_values(
                ascending=False
            )
        )

        top_category = (
            category_revenue.index[0]
        )

        top_category_revenue = (
            category_revenue.iloc[0]
        )

        st.info(
            f"""
🛍️ **Top Revenue Category**

### {top_category}

Revenue: **{top_category_revenue:,.2f}**
"""
        )


# =========================================================
# TOP CUSTOMER SEGMENT
# =========================================================

with summary3:

    if (
        "customer_segment"
        in dashboard_df.columns
        and "profit"
        in dashboard_df.columns
    ):

        segment_profit = (
            dashboard_df
            .groupby(
                "customer_segment"
            )["profit"]
            .mean()
            .sort_values(
                ascending=False
            )
        )

        top_segment = (
            segment_profit.index[0]
        )

        top_segment_profit = (
            segment_profit.iloc[0]
        )

        st.info(
            f"""
📈 **Highest Avg Profit Segment**

### {top_segment}

Average Profit: **{top_segment_profit:,.2f}**
"""
        )


# =========================================================
# RESULTS TABS
# =========================================================

(
    tab_overview,
    tab_quality,
    tab_metrics,
    tab_charts,
    tab_insights,
    tab_chat,
    tab_report,
) = st.tabs(
    [
        "📋 Overview",
        "🧹 Data Quality",
        "📊 Metrics",
        "📈 Charts",
        "🧠 AI Insights",
        "💬 Ask Dataset",
        "📑 Full Report",
    ]
)


# =========================================================
# OVERVIEW
# =========================================================

with tab_overview:

    st.header(
        "📋 Clean Dataset Overview"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Rows",
        f"{result.profile['n_rows']:,}",
    )

    col2.metric(
        "Columns",
        f"{result.profile['n_columns']:,}",
    )

    col3.metric(
        "Duplicates Removed",
        f"{result.cleaning_report.duplicates_removed:,}",
    )

    col4.metric(
        "Charts Generated",
        f"{len(result.charts):,}",
    )

    st.subheader(
        "🧹 Cleaned Data"
    )

    st.dataframe(
        result.clean_df.head(50),
        use_container_width=True,
    )

    st.subheader(
        "🔍 Column Profile"
    )

    profile_rows = []

    for column in result.profile.get(
        "columns",
        [],
    ):

        profile_rows.append(
            {
                "Column": column.get(
                    "name"
                ),
                "Data Type": column.get(
                    "dtype"
                ),
                "Unique Values": column.get(
                    "n_unique"
                ),
                "Missing %": column.get(
                    "null_pct"
                ),
            }
        )

    if profile_rows:

        st.dataframe(
            pd.DataFrame(
                profile_rows
            ),
            use_container_width=True,
            hide_index=True,
        )


# =========================================================
# DATA QUALITY
# =========================================================

with tab_quality:

    st.header(
        "🧹 Data Quality Report"
    )

    q1, q2 = st.columns(2)

    q1.metric(
        "Duplicates Removed",
        result.cleaning_report.duplicates_removed,
    )

    q2.metric(
        "Final Rows",
        len(result.clean_df),
    )

    st.markdown(
        "**Columns dropped due to missing values:**"
    )

    st.write(
        result.cleaning_report.columns_dropped
        or "None"
    )

    st.markdown(
        "**Missing Values Handled:**"
    )

    st.json(
        result.cleaning_report.missing_value_summary
    )

    st.markdown(
        "**Outliers Detected — IQR Method:**"
    )

    st.json(
        result.cleaning_report.outlier_summary
    )


# =========================================================
# METRICS
# =========================================================

with tab_metrics:

    st.header(
        "📊 Calculated Metrics"
    )

    for section_name, section_data in (
        result.metrics.items()
    ):

        st.subheader(
            section_name
            .replace("_", " ")
            .title()
        )

        if isinstance(
            section_data,
            (dict, list),
        ):

            st.json(
                section_data
            )

        else:

            st.write(
                section_data
            )


# =========================================================
# CHARTS
# =========================================================

with tab_charts:

    st.header(
        "📈 Generated Visualizations"
    )

    if result.charts:

        for index, (
            name,
            fig,
        ) in enumerate(
            result.charts.items()
        ):

            st.subheader(
                name
                .replace("_", " ")
                .title()
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                key=f"chart_{index}_{name}",
            )

    else:

        st.info(
            "No charts generated."
        )


# =========================================================
# AI INSIGHTS
# =========================================================

with tab_insights:

    st.header(
        "🧠 AI-Generated Insights"
    )

    st.caption(
        f"Generated using Groq • {MODEL}"
    )

    st.markdown(
        result.insights_text
    )


# =========================================================
# ASK DATASET
# =========================================================

with tab_chat:

    st.header(
        "💬 Ask Your Dataset"
    )

    st.markdown(
        "Ask questions about your dataset in plain English."
    )

    st.markdown(
        """
**Examples:**

- Which region generated the most revenue?
- Which product category generated the most revenue?
- Which customer segment has the highest average profit?
- What is the average customer rating?
- What factors are related to profit?
"""
    )

    st.markdown("---")

    st.text_area(
        "🔎 Your Question",
        key="question",
        placeholder=(
            "Example: Which region generated the most revenue?"
        ),
        height=110,
    )

    st.markdown(
        "### ⚡ Quick Questions"
    )

    quick1, quick2, quick3 = st.columns(3)

    with quick1:

        if st.button(
            "💰 Top Revenue Region",
            use_container_width=True,
        ):

            st.session_state.question = (
                "Which region generated the most revenue?"
            )

            st.rerun()

    with quick2:

        if st.button(
            "📦 Best Category",
            use_container_width=True,
        ):

            st.session_state.question = (
                "Which product category generated the most revenue?"
            )

            st.rerun()

    with quick3:

        if st.button(
            "📈 Profit Factors",
            use_container_width=True,
        ):

            st.session_state.question = (
                "What factors are related to profit?"
            )

            st.rerun()

    st.markdown("---")

    ask_question = st.button(
        "🤖 Analyze Question",
        type="primary",
        use_container_width=True,
    )

    if ask_question:

        question = (
            st.session_state.question.strip()
        )

        if not question:

            st.warning(
                "⚠️ Please enter a question."
            )

        else:

            try:

                with st.spinner(
                    "🧠 AI is analyzing your dataset..."
                ):

                    answer = answer_dataset_question(
                        df=result.clean_df,
                        question=question,
                        model=MODEL,
                        api_key=GROQ_API_KEY,
                    )

                st.markdown("---")

                # =================================================
                # AI ANSWER
                # =================================================

                st.header(
                    "🧠 AI Answer"
                )

                st.markdown(
                    answer
                )

                # =================================================
                # VERIFIED ANALYSIS
                # =================================================

                st.markdown("---")

                st.header(
                    "🛡️ Verified Analysis"
                )

                st.caption(
                    "Numerical results are calculated directly "
                    "from the cleaned dataset using Pandas."
                )

                question_lower = (
                    question.lower()
                )

                clean_df = result.clean_df

                # =================================================
                # REGION → REVENUE
                # =================================================

                if (
                    "region"
                    in question_lower
                    and "revenue"
                    in question_lower
                    and "region"
                    in clean_df.columns
                    and "revenue"
                    in clean_df.columns
                ):

                    verified = (
                        verify_group_comparison(
                            clean_df,
                            "region",
                            "revenue",
                            "sum",
                        )
                    )

                    if verified["verified"]:

                        st.success(
                            "✅ Result verified by Pandas"
                        )

                        c1, c2 = st.columns(2)

                        c1.metric(
                            "🏆 Top Region",
                            verified["winner"],
                        )

                        c2.metric(
                            "💰 Revenue",
                            f"{verified['winner_value']:,.2f}",
                        )

                        breakdown = pd.DataFrame(
                            [
                                {
                                    "Region": key,
                                    "Revenue": value,
                                }
                                for key, value
                                in verified[
                                    "breakdown"
                                ].items()
                            ]
                        )

                        st.dataframe(
                            breakdown,
                            use_container_width=True,
                            hide_index=True,
                        )

                # =================================================
                # CATEGORY → REVENUE
                # =================================================

                elif (
                    (
                        "category"
                        in question_lower
                        or "product"
                        in question_lower
                    )
                    and "revenue"
                    in question_lower
                    and "product_category"
                    in clean_df.columns
                    and "revenue"
                    in clean_df.columns
                ):

                    verified = (
                        verify_group_comparison(
                            clean_df,
                            "product_category",
                            "revenue",
                            "sum",
                        )
                    )

                    if verified["verified"]:

                        st.success(
                            "✅ Result verified by Pandas"
                        )

                        c1, c2 = st.columns(2)

                        c1.metric(
                            "🏆 Top Category",
                            verified["winner"],
                        )

                        c2.metric(
                            "💰 Revenue",
                            f"{verified['winner_value']:,.2f}",
                        )

                        breakdown = pd.DataFrame(
                            [
                                {
                                    "Product Category": key,
                                    "Revenue": value,
                                }
                                for key, value
                                in verified[
                                    "breakdown"
                                ].items()
                            ]
                        )

                        st.dataframe(
                            breakdown,
                            use_container_width=True,
                            hide_index=True,
                        )

                # =================================================
                # CUSTOMER SEGMENT → AVERAGE PROFIT
                # =================================================

                elif (
                    "segment"
                    in question_lower
                    and "profit"
                    in question_lower
                    and "customer_segment"
                    in clean_df.columns
                    and "profit"
                    in clean_df.columns
                ):

                    verified = (
                        verify_group_comparison(
                            clean_df,
                            "customer_segment",
                            "profit",
                            "mean",
                        )
                    )

                    if verified["verified"]:

                        st.success(
                            "✅ Result verified by Pandas"
                        )

                        c1, c2 = st.columns(2)

                        c1.metric(
                            "🏆 Top Segment",
                            verified["winner"],
                        )

                        c2.metric(
                            "📈 Average Profit",
                            f"{verified['winner_value']:,.2f}",
                        )

                        breakdown = pd.DataFrame(
                            [
                                {
                                    "Customer Segment": key,
                                    "Average Profit": value,
                                }
                                for key, value
                                in verified[
                                    "breakdown"
                                ].items()
                            ]
                        )

                        st.dataframe(
                            breakdown,
                            use_container_width=True,
                            hide_index=True,
                        )

                # =================================================
                # AVERAGE RATING
                # =================================================

                elif (
                    "rating"
                    in question_lower
                    and "customer_rating"
                    in clean_df.columns
                ):

                    verified = (
                        verify_average(
                            clean_df,
                            "customer_rating",
                        )
                    )

                    if verified["verified"]:

                        st.success(
                            "✅ Result verified by Pandas"
                        )

                        st.metric(
                            "⭐ Average Customer Rating",
                            f"{verified['mean']:.2f} / 5",
                        )

                        st.caption(
                            f"Calculated from "
                            f"{verified['count']:,} valid ratings."
                        )

                # =================================================
                # CORRELATION
                # =================================================

                elif (
                    "correlation"
                    in question_lower
                    or "related"
                    in question_lower
                    or "relationship"
                    in question_lower
                ):

                    numeric_columns = list(
                        clean_df
                        .select_dtypes(
                            include="number"
                        )
                        .columns
                    )

                    if len(
                        numeric_columns
                    ) >= 2:

                        corr_df = (
                            clean_df[
                                numeric_columns
                            ]
                            .corr()
                            .round(3)
                        )

                        rows = []

                        for i, col_a in enumerate(
                            numeric_columns
                        ):

                            for col_b in numeric_columns[
                                i + 1:
                            ]:

                                value = corr_df.loc[
                                    col_a,
                                    col_b,
                                ]

                                if pd.isna(
                                    value
                                ):

                                    continue

                                rows.append(
                                    {
                                        "Variable A": col_a,
                                        "Variable B": col_b,
                                        "Correlation": float(
                                            value
                                        ),
                                    }
                                )

                        if rows:

                            correlation_table = (
                                pd.DataFrame(
                                    rows
                                )
                            )

                            correlation_table[
                                "Absolute Correlation"
                            ] = (
                                correlation_table[
                                    "Correlation"
                                ].abs()
                            )

                            correlation_table = (
                                correlation_table
                                .sort_values(
                                    "Absolute Correlation",
                                    ascending=False,
                                )
                                .drop(
                                    columns=[
                                        "Absolute Correlation"
                                    ]
                                )
                            )

                            st.success(
                                "✅ Correlations verified by Pandas"
                            )

                            st.dataframe(
                                correlation_table,
                                use_container_width=True,
                                hide_index=True,
                            )

                else:

                    st.info(
                        "ℹ️ The AI answer was generated "
                        "successfully. Automatic verification "
                        "is available for common revenue, "
                        "profit, rating, region, category, "
                        "segment, and correlation questions."
                    )

            except Exception as exc:

                st.error(
                    f"❌ Could not answer question: {exc}"
                )


# =========================================================
# FULL REPORT
# =========================================================

with tab_report:

    st.header(
        "📑 Full Analysis Report"
    )

    st.markdown(
        result.report_md
    )

    st.download_button(
        "⬇️ Download Markdown Report",
        data=result.report_md,
        file_name="analysis_report.md",
        mime="text/markdown",
        use_container_width=True,
    )