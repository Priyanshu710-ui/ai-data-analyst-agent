# 🤖 AI Data Analyst Agent

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" alt="Plotly" />
  <img src="https://img.shields.io/badge/Groq%20AI-F55036?style=for-the-badge" alt="Groq AI" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
</p>

<h3 align="center">📂 Upload → 🧹 Clean → 🔍 Profile → 📊 Analyze → 📈 Visualize → 🧠 Explain → 💬 Ask → 🛡️ Verify → 📄 Report</h3>

<p align="center">
  <strong>Turn messy CSV & Excel files into understandable, decision-ready insights.</strong><br/>
  AI handles the explanation. Pandas handles the numbers.
</p>

<p align="center">
  <a href="https://ai-data-analyst-agent-cchcy2megkox2hjvcxnfyr.streamlit.app/"><strong>🚀 LIVE DEMO</strong></a> •
  <a href="https://github.com/Priyanshu710-ui/ai-data-analyst-agent"><strong>⭐ REPOSITORY</strong></a>
</p>

---

## ⚡ What is this?

**AI Data Analyst Agent** is an end-to-end data-analysis application built to automate the boring parts of exploratory data analysis.

Drop in a **CSV, TSV, XLSX, or XLS** file and the application can clean the data, profile it, calculate metrics, generate interactive charts, produce AI-powered insights, answer supported questions in natural language, verify numerical answers with Pandas, and generate a report.

The core design principle is simple:

> **Let the LLM explain the data — never make the LLM the source of truth for the numbers.**

The application orchestrates these stages in a predictable pipeline, with each operation separated into its own module. fileciteturn3file0L2-L2

---

## 🚀 Live Demo

### 👉 [OPEN THE AI DATA ANALYST](https://ai-data-analyst-agent-cchcy2megkox2hjvcxnfyr.streamlit.app/)

Try the deployed app with the built-in sample dataset, or upload your own data.

> **Heads-up:** Streamlit Cloud may sleep an inactive app. Use the wake-up control when needed.

---

## 🎯 Why it is different

Most “AI data analysts” stop at **upload → chatbot**.

This one is designed more like a real analytics workflow:

```text
                         ┌───────────────────┐
                         │   CSV / Excel     │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │   🧹 Data Clean   │
                         │ duplicates /      │
                         │ missing / outlier │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │   🔍 Profiling    │
                         │ schema / stats /  │
                         │ distributions     │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │   📊 Metrics      │
                         │ aggregates /      │
                         │ correlations      │
                         └─────────┬─────────┘
                                   │
                      ┌────────────┴────────────┐
                      ▼                         ▼
             ┌─────────────────┐       ┌──────────────────┐
             │  📈 Plotly      │       │   🧠 Groq AI     │
             │  Visualizations │       │   Insights       │
             └────────┬────────┘       └─────────┬────────┘
                      │                          │
                      └────────────┬─────────────┘
                                   ▼
                         ┌───────────────────┐
                         │   💬 Dataset Q&A  │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │ 🛡️ Pandas Verify │
                         │ numerical truth  │
                         └─────────┬─────────┘
                                   │
                      ┌────────────┴────────────┐
                      ▼                         ▼
             ┌─────────────────┐       ┌──────────────────┐
             │  📋 Dashboard   │       │   📄 Report      │
             └─────────────────┘       └──────────────────┘
```

---

## ✨ Features

### 🧹 Automated Data Cleaning

- Detect and remove duplicate records
- Handle missing values
- Detect numerical outliers
- Produce a cleaning summary

### 🔍 Dataset Profiling

- Row and column counts
- Data types
- Unique-value counts
- Missing-value analysis
- Numerical statistics
- Categorical summaries

### 📊 Analytical Metrics

- Descriptive statistics
- Group-level comparisons
- Revenue / profit analysis
- Correlation analysis
- Dataset-level business metrics

### 📈 Interactive Visualizations

Automatically generated Plotly charts can cover common analytical views such as:

- Revenue by region
- Revenue by product category
- Profit by customer segment
- Numeric distributions
- Correlations
- Other useful dataset-level relationships

### 🧠 AI-Powered Insights

The AI layer turns calculated profile and metric information into human-readable findings such as:

- **Overview**
- **Data Quality**
- **Key Findings**
- **Recommendations**

The model can be configured with `LLM_MODEL`.

### 💬 Ask Your Dataset

Ask supported analytical questions in plain English instead of writing SQL:

```text
Which region generated the most revenue?
Which customer segment has the highest average profit?
What is the average customer rating?
What factors are related to profit?
```

### 🛡️ Verified Numerical Answers

For supported questions, the application calculates the answer from the cleaned Pandas DataFrame and can pair that verified result with an AI explanation.

```text
USER QUESTION
      ↓
QUESTION LOGIC
      ↓
PANDAS CALCULATION
      ↓
VERIFIED RESULT
      ↓
AI EXPLANATION
```

That separation is the project's biggest trust feature.

### 📋 Executive-Style Dashboard

Surface useful KPIs and business views including:

- Total Revenue
- Total Profit
- Total Orders
- Average Customer Rating
- Revenue by Region
- Revenue by Category
- Customer Segment Performance
- Key findings

### 📄 Automated Reporting

Generate a report containing the profile, cleaning results, metrics, visualizations, AI insights, and recommendations.

---

## 🧠 Architecture

The project is intentionally modular. The main `DataAnalystAgent` orchestrates cleaning, profiling, metrics, chart generation, AI insights, and report generation into a single `AnalysisResult`. fileciteturn3file0L2-L2

```text
┌──────────────────────────────────────────────────────────────┐
│                       Streamlit UI                           │
│                      app.py                                  │
└──────────────────────────────┬───────────────────────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────┐
│                    DataAnalystAgent                          │
│                       src/agent.py                           │
└───────┬──────────┬──────────┬─────────┬──────────┬──────────┘
        │          │          │         │          │
        ▼          ▼          ▼         ▼          ▼
     Cleaning   Profiling   Metrics   Charts   AI Insights
        │          │          │         │          │
        └──────────┴──────────┴────┬────┴──────────┘
                                   ▼
                           Report Generator
                                   │
                                   ▼
                                Report
```

### Design idea

Each operation is isolated so the project can evolve later into a more advanced **tool-calling or multi-agent architecture** without replacing the whole application. fileciteturn3file0L2-L2

---

## 🛠️ Tech Stack

| Technology | Role |
|---|---|
| **Python 3.11+** | Core application |
| **Streamlit** | Interactive web UI |
| **Pandas** | Data processing + numerical verification |
| **NumPy** | Numerical operations |
| **SciPy** | Statistical analysis |
| **Plotly** | Interactive charts |
| **Groq** | LLM-powered insights and Q&A |
| **FastAPI** | API layer |
| **Uvicorn** | API server |
| **Pydantic** | Data validation |
| **python-dotenv** | Environment configuration |
| **OpenPyXL** | Excel file support |
| **ReportLab** | Report generation |

These dependencies are defined in the project's `requirements.txt`. fileciteturn4file0L2-L2

---

## 📁 Project Structure

```text
ai-data-analyst-agent/
│
├── app.py                         # Streamlit application
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment template
├── .gitignore
│
├── api/
│   └── main.py                    # FastAPI layer
│
├── src/
│   ├── agent.py                   # Main orchestration
│   ├── data_loader.py             # CSV / TSV / Excel loading
│   ├── data_cleaning.py            # Cleaning + quality checks
│   ├── profiling.py                # Dataset profiling
│   ├── metrics.py                  # Analytics + metrics
│   ├── visualization.py            # Chart generation
│   ├── insights.py                 # LLM insights
│   ├── data_chat.py                # Dataset Q&A
│   ├── verified_analysis.py        # Numerical verification
│   └── report_generator.py         # Report generation
│
├── sample_data/
│   └── sample_sales.csv
│
└── outputs/                        # Generated artifacts
```

---

## ⚡ Run Locally

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Priyanshu710-ui/ai-data-analyst-agent.git
cd ai-data-analyst-agent
```

### 2️⃣ Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python -m venv venv
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
LLM_MODEL=openai/gpt-oss-120b
```

The application reads the API key and model configuration from environment variables. fileciteturn2file0L2-L2

> 🔐 Never commit a real API key to GitHub.

### 5️⃣ Start the app

```bash
streamlit run app.py
```

Then open the local Streamlit URL shown in your terminal.

---

## 🧪 Try It in 30 Seconds

```text
1. Open the Live Demo
2. Click “🧪 Try Sample Dataset”
3. Run the analysis
4. Explore the dashboard
5. Check Metrics + Charts
6. Read AI Insights
7. Ask a dataset question
8. Compare with verified analysis
9. Generate the report
```

The Streamlit UI includes CSV/TSV/Excel upload support and a built-in sample-dataset path. fileciteturn2file0L2-L2

---

## 🔐 Environment Variables

| Variable | Required | Example |
|---|:---:|---|
| `GROQ_API_KEY` | ✅ for AI features | `gsk_...` |
| `LLM_MODEL` | Optional | `openai/gpt-oss-120b` |

For Streamlit Cloud, add them under your app's **Secrets** settings.

```toml
GROQ_API_KEY = "your_groq_api_key_here"
LLM_MODEL = "openai/gpt-oss-120b"
```

---

## 💬 Example Questions

Try questions like:

> 💰 Which region generated the most revenue?

> 📦 Which product category is most profitable?

> ⭐ What is the average customer rating?

> 👥 Which customer segment has the highest average profit?

> 📈 What factors are related to profit?

For supported numerical questions, the application can calculate the result directly from the cleaned dataset before presenting the answer. fileciteturn2file0L2-L2

---

## 🔥 What this project demonstrates

```text
Python
  │
  ├── Data Cleaning
  ├── Exploratory Data Analysis
  ├── Statistics
  ├── Interactive Visualization
  │
  └── AI Engineering
        │
        ├── LLM Integration
        ├── Natural-Language Q&A
        ├── Agent Orchestration
        └── Numerical Verification

                 ↓

        🚀 END-TO-END AI DATA ANALYST
```

### Skills demonstrated

- Data preprocessing
- Exploratory data analysis
- Statistical reasoning
- Business analytics
- Interactive visualization
- LLM integration
- AI-agent orchestration
- Natural-language interfaces
- Deterministic numerical verification
- Streamlit development
- FastAPI development
- Automated reporting

---

## ✅ Feature Checklist

| Capability | Status |
|---|:---:|
| CSV / TSV Upload | ✅ |
| Excel Upload | ✅ |
| Automated Cleaning | ✅ |
| Dataset Profiling | ✅ |
| Statistical Metrics | ✅ |
| Correlation Analysis | ✅ |
| Interactive Charts | ✅ |
| Groq AI Insights | ✅ |
| Natural-Language Dataset Q&A | ✅ |
| Pandas Numerical Verification | ✅ |
| Executive Dashboard | ✅ |
| Automated Reports | ✅ |
| Live Deployment | ✅ |

---

## 🌟 Project Philosophy

### **AI should explain. Code should calculate.**

The project deliberately separates probabilistic language generation from deterministic data operations. That makes the workflow easier to reason about and gives numerical questions a clear verification path.

It is not trying to replace a data analyst with one giant prompt.

It is building a **modular analyst workflow** around the tools that are good at each job.

---

## 🗺️ Roadmap

Ideas for future iterations:

- [ ] More dataset-specific question patterns
- [ ] Deeper statistical tests
- [ ] Better automatic chart selection
- [ ] Multi-file analysis
- [ ] Conversational analysis history
- [ ] More export formats
- [ ] Stronger tool-calling / multi-agent architecture
- [ ] Automated insight validation and confidence indicators

---

## 👨‍💻 Author

### **Priyanshu Sharma**

Building practical AI + data applications with Python.

- 🔗 [GitHub — Priyanshu710-ui](https://github.com/Priyanshu710-ui)
- 🚀 [Live Demo — AI Data Analyst Agent](https://ai-data-analyst-agent-cchcy2megkox2hjvcxnfyr.streamlit.app/)
- 📦 [Repository — ai-data-analyst-agent](https://github.com/Priyanshu710-ui/ai-data-analyst-agent)

---

## ⭐ Like the project?

A GitHub ⭐ helps a lot and makes it easier for others to discover the project.

```text
            ┌──────────────────────────┐
            │   RAW DATA               │
            │          ↓               │
            │   CLEAN + PROFILE       │
            │          ↓               │
            │   ANALYZE + VISUALIZE   │
            │          ↓               │
            │   AI EXPLAINS           │
            │          ↓               │
            │   PANDAS VERIFIES       │
            │          ↓               │
            │   DECISION-READY REPORT │
            └──────────────────────────┘
```

**Build less spreadsheet busywork. Get more useful answers from your data.**

---

## 📄 License

MIT License.
