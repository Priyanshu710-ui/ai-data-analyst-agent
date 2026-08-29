# 🤖 AI Data Analyst Agent

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/Groq-AI-F55036?style=for-the-badge" alt="Groq AI" />
</p>

<h3 align="center">Upload → Clean → Analyze → Visualize → Ask → Verify → Report</h3>

<p align="center">
  An end-to-end AI-powered data analysis platform that transforms raw CSV/Excel datasets into interactive analytics, business insights, verified answers, and executive-ready reports.
</p>

<p align="center">
  <a href="https://ai-data-analyst-agent-cchcy2megkox2hjvcxnfyr.streamlit.app/">🚀 LIVE DEMO</a> •
  <a href="https://github.com/Priyanshu710-ui/ai-data-analyst-agent">⭐ GitHub Repository</a>
</p>

---

## 🚀 Live Demo

### 👉 [OPEN AI DATA ANALYST AGENT](https://ai-data-analyst-agent-cchcy2megkox2hjvcxnfyr.streamlit.app/)

Upload your own **CSV / TSV / Excel** file or use the built-in sample dataset to see the complete pipeline in action.

> **Note:** Streamlit Cloud may put inactive apps to sleep. If the app is sleeping, use the wake-up button and give it a moment to start.

---

## 🧠 What Is This?

**AI Data Analyst Agent** is a complete analytics application that automates the repetitive workflow of exploratory data analysis.

Instead of manually cleaning a dataset, calculating statistics, creating charts, and writing findings, the agent coordinates the entire workflow:

```text
                 📂 DATASET
                     │
                     ▼
               🧹 CLEAN DATA
                     │
                     ▼
              🔍 PROFILE DATA
                     │
                     ▼
              📊 CALCULATE
                 METRICS
                     │
                     ▼
               📈 CHARTS
                     │
                     ▼
              🧠 GROQ AI
                INSIGHTS
                     │
                     ▼
             💬 DATASET Q&A
                     │
                     ▼
             🛡️ VERIFY WITH
                  PANDAS
                     │
                     ▼
             📋 DASHBOARD
                     │
                     ▼
              📄 REPORT
```

### The core idea

> **AI explains the data. Pandas calculates and verifies the numbers.**

That separation makes the application more trustworthy for analytical questions.

---

## ✨ Features

### 🧹 Automated Data Cleaning
- Duplicate detection and removal
- Missing-value handling
- Numerical outlier detection
- Cleaning summary and quality report

### 🔍 Automatic Dataset Profiling
- Dataset dimensions
- Column data types
- Unique-value counts
- Missing-value percentages
- Numeric statistics
- Categorical summaries

### 📊 Statistical Analysis
- Descriptive statistics
- Correlation analysis
- Revenue and profit analysis
- Group-level comparisons
- Dataset-specific metrics

### 📈 Automatic Visualization
Generate charts automatically for important relationships and distributions, including:

- Revenue by region
- Revenue by product category
- Profit by customer segment
- Numeric distributions
- Correlations
- Other useful dataset-level visualizations

### 🧠 Groq AI Insights
The LLM analyzes the computed dataset summary and produces:

- **Overview**
- **Data Quality**
- **Key Findings**
- **Recommendations**

The model is configurable through `LLM_MODEL`.

### 💬 Ask Your Dataset
Ask questions naturally:

> **Which region generated the most revenue?**

> **Which customer segment has the highest average profit?**

> **What is the average customer rating?**

> **What factors are related to profit?**

No SQL required for supported questions.

### 🛡️ Verified Analysis
For supported numerical questions, the result is calculated directly from the cleaned dataset using Pandas.

```text
             USER QUESTION
                    ↓
            QUESTION LOGIC
                    ↓
             PANDAS QUERY
                    ↓
          VERIFIED NUMERICAL RESULT
                    ↓
              AI EXPLANATION
```

This helps prevent an LLM from simply guessing a numerical answer.

### 📋 Executive Dashboard
A business-focused dashboard surfaces:

- Total Revenue
- Total Profit
- Total Orders
- Average Customer Rating
- Revenue by Region
- Revenue by Category
- Customer Segment Performance
- Key business findings

### 📄 Automated Reporting
Generate a complete report containing the dataset profile, cleaning results, metrics, visualizations, AI insights, and recommendations.

---

## 🖥️ Application Flow

| Stage | What happens |
|---|---|
| 📂 Upload | CSV, TSV, XLSX, or XLS dataset |
| 🧹 Clean | Missing values, duplicates, outliers |
| 🔍 Profile | Understand columns and distributions |
| 📊 Analyze | Calculate statistics and correlations |
| 📈 Visualize | Generate useful charts automatically |
| 🧠 Explain | Groq generates business insights |
| 💬 Ask | Query the dataset in plain English |
| 🛡️ Verify | Pandas validates supported numerical answers |
| 📋 Dashboard | Present executive-level KPIs |
| 📄 Report | Generate a complete analysis report |

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Core application logic |
| **Pandas** | Data processing and verification |
| **NumPy** | Numerical operations |
| **SciPy** | Statistical analysis |
| **Plotly** | Interactive visualization |
| **Streamlit** | Web application UI |
| **Groq API** | LLM-powered insights and Q&A |
| **FastAPI** | API layer |
| **Uvicorn** | API server |
| **python-dotenv** | Environment configuration |
| **ReportLab** | Report generation |

---

## 📁 Project Structure

```text
ai-data-analyst-agent/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── api/
│   └── main.py
│
├── src/
│   ├── agent.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── profiling.py
│   ├── metrics.py
│   ├── visualization.py
│   ├── insights.py
│   ├── data_chat.py
│   ├── verified_analysis.py
│   └── report_generator.py
│
├── sample_data/
│   └── sample_sales.csv
│
└── outputs/
```

---

## ⚡ Run Locally

### 1. Clone

```bash
git clone https://github.com/Priyanshu710-ui/ai-data-analyst-agent.git
cd ai-data-analyst-agent
```

### 2. Create virtual environment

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

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Groq

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
LLM_MODEL=openai/gpt-oss-120b
```

**Never commit your real API key.**

### 5. Run

```bash
streamlit run app.py
```

Open the local URL displayed by Streamlit.

---

## 🧪 Try It in 30 Seconds

1. Open the [🚀 Live Demo](https://ai-data-analyst-agent-cchcy2megkox2hjvcxnfyr.streamlit.app/).
2. Click **Try Sample Dataset**.
3. Run the full analysis.
4. Explore **Overview** and **Data Quality**.
5. Check **Metrics** and **Charts**.
6. Read **AI Insights**.
7. Ask a question in **Ask Your Dataset**.
8. Compare the answer with **Verified Analysis**.
9. Open **Full Report**.

---

## 🔐 Environment Variables

| Variable | Required | Example |
|---|---|---|
| `GROQ_API_KEY` | For AI features | `gsk_...` |
| `LLM_MODEL` | Optional | `openai/gpt-oss-120b` |

For Streamlit Cloud, add these values under **App → Settings → Secrets**.

```toml
GROQ_API_KEY = "your_groq_api_key_here"
LLM_MODEL = "openai/gpt-oss-120b"
```

---

## 🎯 Example Questions

The dataset assistant can handle questions such as:

```text
💰 Which region generated the most revenue?
📦 Which product category is most profitable?
⭐ What is the average customer rating?
👥 Which customer segment has the highest average profit?
📈 What factors are related to profit?
```

For supported numerical questions, the app can show a Pandas-calculated result alongside the AI explanation.

---

## 💼 Why This Project Stands Out

This isn't just a chatbot wrapped around a CSV.

It combines:

```text
Python
  +
Data Engineering
  +
Statistical Analysis
  +
Visualization
  +
LLM Integration
  +
Agent Orchestration
  +
Natural Language Q&A
  +
Numerical Verification
  +
Automated Reporting
  =
End-to-End AI Data Analyst
```

### Skills demonstrated

- Python application development
- Data cleaning and preprocessing
- Exploratory data analysis
- Statistical reasoning
- Interactive visualization
- LLM API integration
- AI-agent orchestration
- Natural-language data querying
- Result verification
- Streamlit application development
- FastAPI backend development
- Automated report generation

---

## 🌟 Project Highlights

| Capability | Status |
|---|:---:|
| CSV / Excel Upload | ✅ |
| Automated Cleaning | ✅ |
| Dataset Profiling | ✅ |
| Statistical Metrics | ✅ |
| Correlation Analysis | ✅ |
| Automatic Charts | ✅ |
| Groq AI Insights | ✅ |
| Natural Language Q&A | ✅ |
| Pandas Verification | ✅ |
| Executive Dashboard | ✅ |
| Automated Reports | ✅ |
| Live Deployment | ✅ |

---

## 👨‍💻 Author

### **Priyanshu**

Building practical AI + data applications with Python.

- 🔗 **GitHub:** [Priyanshu710-ui](https://github.com/Priyanshu710-ui)
- 🚀 **Live Project:** [AI Data Analyst Agent](https://ai-data-analyst-agent-cchcy2megkox2hjvcxnfyr.streamlit.app/)
- 📦 **Repository:** [ai-data-analyst-agent](https://github.com/Priyanshu710-ui/ai-data-analyst-agent)

---

## ⭐ Show Some Love

If you found this project useful or interesting, **star the repository ⭐** and feel free to explore the code.

---

## 📄 License

MIT License.
