# 🤖 AI Data Analyst Agent

An AI agent that takes any dataset (CSV/Excel) and performs **end-to-end data
analysis automatically** — cleaning, profiling, statistics, chart generation,
and LLM-written insights — with zero manual EDA.

```
Dataset → AI Agent → Clean Data → Analyze → Calculate Metrics → Generate Charts → Insights/Report
```

## ✨ Features

- 📤 **Dataset upload** (CSV / Excel) via Streamlit UI or FastAPI endpoint
- 🔍 **Automatic data profiling** (types, nulls, uniques, distributions)
- 🧹 **Data-quality checks** (missing values, duplicates, outliers)
- 📊 **Automatic chart generation** (histograms, correlation heatmap, bar/line charts)
- 📐 **Statistical analysis** (descriptive stats, correlations)
- 🧠 **LLM-powered insight generation** (natural-language summary of findings)
- 📝 **Automated report** (Markdown/HTML export of the full analysis)

## 🛠️ Tech Stack

| Purpose | Tool |
|---|---|
| Language | Python 3.10+ |
| Data handling | Pandas |
| Visualization | Matplotlib, Plotly |
| LLM | Anthropic Claude API |
| Agent orchestration | Custom lightweight tool-calling agent (`src/agent.py`) |
| Backend API | FastAPI |
| UI | Streamlit |

## 📁 Project Structure

```
ai-data-analyst-agent/
├── app.py                  # Streamlit UI entry point
├── api/
│   └── main.py              # FastAPI backend (REST API)
├── src/
│   ├── agent.py              # Orchestrates the full pipeline (the "AI agent")
│   ├── data_loader.py         # Load CSV/Excel into a DataFrame
│   ├── data_cleaning.py        # Clean/quality-check the data
│   ├── profiling.py            # Automatic data profiling
│   ├── metrics.py               # Statistical metrics/correlations
│   ├── visualization.py          # Auto chart generation (Plotly)
│   ├── insights.py                # LLM-generated natural language insights
│   └── report_generator.py         # Combine everything into a Markdown report
├── sample_data/
│   └── sample_sales.csv       # Example dataset to try the agent on
├── outputs/                  # Generated charts/reports land here
├── requirements.txt
├── .env.example
└── .gitignore
```

## 🚀 Getting Started (VS Code)

1. **Clone / open this folder in VS Code**

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key**
   ```bash
   cp .env.example .env
   # then edit .env and add your ANTHROPIC_API_KEY
   ```

5. **Run the Streamlit app**
   ```bash
   streamlit run app.py
   ```
   Upload `sample_data/sample_sales.csv` (or your own dataset) and watch the
   agent clean, analyze, chart, and summarize it automatically.

6. **(Optional) Run the FastAPI backend instead**
   ```bash
   uvicorn api.main:app --reload
   ```
   Then POST a file to `http://127.0.0.1:8000/analyze`.

## 🧠 How the Agent Works

`src/agent.py` defines a simple `DataAnalystAgent` that calls each tool in
sequence (mirroring the flow in the project brief):

```
load → clean → profile → compute_metrics → generate_charts → generate_insights → build_report
```

Each step is its own module/function so you can swap implementations (e.g.
plug in a different LLM, add new chart types, or add anomaly detection)
without touching the rest of the pipeline.

## 📈 What You'll Learn

- Building AI agents & tool-calling pipelines
- LLM orchestration (prompting a model over structured data)
- Practical pandas-based data analysis
- Automated visualization generation
- Wiring a data pipeline into both a UI (Streamlit) and an API (FastAPI)

## 💼 Resume Value

This project combines **Python + Data Analysis + LLMs + AI Agents +
Automation** into a single end-to-end application — a strong portfolio piece
that demonstrates practical, product-ready AI engineering skills.

## 📄 License

MIT — use freely for learning and portfolio purposes.
