# 🤖 AI Data Analyst Agent

<p align="center">
  <b>Upload. Clean. Analyze. Visualize. Ask. Verify. Report.</b>
</p>

<p align="center">
  An AI-powered data analysis dashboard that turns raw CSV/Excel files into actionable insights, interactive analytics, verified results, and executive-ready reports.
</p>

<p align="center">
  <a href="https://github.com/Priyanshu710-ui/ai-data-analyst-agent">⭐ GitHub</a> •
  <a href="https://ai-data-analyst-agent.streamlit.app/">🚀 Live Demo</a>
</p>

> **⚡ Built with Streamlit + Pandas + Groq AI**

---

## 🚀 What Is This?

**AI Data Analyst Agent** is an end-to-end analytics application designed to automate the boring parts of exploratory data analysis.

Give it a CSV, TSV, or Excel dataset and the application can:

```text
📂 Dataset
   ↓
🧹 Clean Data
   ↓
🔍 Profile Dataset
   ↓
📊 Calculate Metrics
   ↓
📈 Generate Charts
   ↓
🧠 Groq AI Insights
   ↓
💬 Ask Your Dataset
   ↓
🛡️ Verify Results with Pandas
   ↓
📋 Executive Dashboard
   ↓
📄 Full Report
```

The important part: **AI explains the results, while numerical answers can be verified directly from the cleaned dataset.**

---

## ✨ Highlights

### 🧹 Automated Data Cleaning
- Detects duplicate rows
- Handles missing values
- Flags numerical outliers
- Produces a cleaning report

### 🔍 Dataset Profiling
Automatically reports:
- Row and column counts
- Data types
- Unique values
- Missing-value percentages
- Numeric statistics
- Categorical summaries

### 📊 Analytics & Visualization
Automatically calculates statistics and creates charts for useful patterns such as:
- Revenue by region
- Revenue by product category
- Profit by customer segment
- Numeric distributions
- Correlations
- Other dataset-specific visualizations

### 🧠 Groq-Powered AI Insights
Uses a Groq-hosted LLM to generate:
- Dataset overview
- Data-quality explanation
- Key findings
- Business recommendations

The model can be configured through `.env` using `LLM_MODEL`.

### 💬 Ask Your Dataset
Ask questions in plain English, for example:

> **Which region generated the most revenue?**

> **Which customer segment has the highest average profit?**

> **What is the average customer rating?**

> **What factors are related to profit?**

### 🛡️ Verified Analysis
For supported numerical questions, the application calculates the result directly with **Pandas** instead of blindly trusting an LLM response.

This creates a useful separation:

```text
LLM → explains
Pandas → calculates / verifies
```

### 📋 Executive Dashboard
After analysis, the app provides a business-friendly dashboard with:
- Total revenue
- Total profit
- Total orders
- Average customer rating
- Revenue by region
- Revenue by category
- Customer-segment performance
- Quick business summaries

### 📄 Automated Reports
Generate an analysis report containing the dataset profile, data-quality results, metrics, charts, insights, and recommendations.

---

## 🖥️ Live Demo

### 🚀 [Open AI Data Analyst Agent](https://ai-data-analyst-agent.streamlit.app/)

> If the hosted app is sleeping, give it a moment to wake up.

### Deploy your own copy

[![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=Priyanshu710-ui/ai-data-analyst-agent&branch=main&mainModule=app.py)

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| UI | Streamlit |
| Data Processing | Pandas, NumPy |
| Statistics | SciPy |
| Visualization | Plotly, Streamlit charts |
| AI | Groq API |
| Model | Configurable via `LLM_MODEL` |
| File Support | CSV, TSV, XLSX, XLS |
| API | FastAPI + Uvicorn |
| Environment | python-dotenv |
| Reports | Markdown / ReportLab |

---

## 📁 Project Structure

```text
ai-data-analyst-agent/
│
├── app.py                         # Main Streamlit application
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment variable template
├── .gitignore
│
├── api/
│   └── main.py                    # FastAPI backend
│
├── src/
│   ├── agent.py                   # Main analysis orchestrator
│   ├── data_loader.py             # CSV / Excel loading
│   ├── data_cleaning.py           # Cleaning + quality checks
│   ├── profiling.py               # Dataset profiling
│   ├── metrics.py                 # Statistics + correlations
│   ├── visualization.py            # Chart generation
│   ├── insights.py                # Groq AI insight generation
│   ├── data_chat.py               # Natural-language dataset Q&A
│   ├── verified_analysis.py       # Pandas-backed result verification
│   └── report_generator.py         # Report creation
│
├── sample_data/
│   └── sample_sales.csv            # Ready-to-use demo dataset
│
└── outputs/                       # Generated analysis outputs
```

---

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Priyanshu710-ui/ai-data-analyst-agent.git
cd ai-data-analyst-agent
```

### 2. Create a virtual environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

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

Never commit your real API key. `.env` is ignored by Git.

### 5. Start the app

```bash
streamlit run app.py
```

Then open the local Streamlit URL shown in the terminal.

---

## 🧪 Quick Demo

You don't need to prepare a dataset first.

1. Start the app.
2. Click **🧪 Try Sample Dataset**.
3. Click **🚀 Run Full AI Analysis**.
4. Explore the dashboard.
5. Open **AI Insights** for Groq-generated analysis.
6. Use **Ask Your Dataset** to ask questions in plain English.
7. Check **Verified Analysis** for Pandas-backed numerical results.
8. Open the report when you want the complete analysis.

---

## 🔐 Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Yes for AI features | Groq API key |
| `LLM_MODEL` | No | Groq model name; defaults to `openai/gpt-oss-120b` |

The application can still perform the non-LLM data-analysis pipeline without an AI key, but AI-generated insights and dataset Q&A require Groq access.

---

## 🧠 Why the Verification Layer Matters

A normal LLM chatbot may produce a plausible-looking numerical answer without actually calculating it from the complete dataset.

This project adds a verification layer for supported questions:

```text
User Question
     ↓
Question Understanding
     ↓
Pandas Calculation
     ↓
Verified Numerical Result
     ↓
AI Explanation
```

That makes the application much more useful for analytical workflows where **correct numbers matter**.

---

## 📌 Example Output

For a sales dataset, the application can answer questions such as:

```text
🏆 Top Revenue Region
West

Revenue: 225,252.08
```

and provide the underlying region-by-region calculation so the result is transparent and reproducible.

---

## 🎯 Use Cases

- Business intelligence demos
- Sales analytics
- Exploratory data analysis
- Portfolio projects
- Data-quality auditing
- Dataset Q&A
- Automated reporting
- AI-assisted analytics workflows

---

## 💼 Portfolio Value

This project demonstrates practical experience with:

- Python
- Pandas
- Streamlit
- FastAPI
- LLM integration
- Groq API
- Data cleaning
- Statistical analysis
- Data visualization
- AI-agent orchestration
- Result verification
- Automated reporting

It is built as a complete application rather than a single notebook or isolated model demo.

---

## 👨‍💻 Author

**Priyanshu**

- GitHub: [@Priyanshu710-ui](https://github.com/Priyanshu710-ui)
- Repository: [AI Data Analyst Agent](https://github.com/Priyanshu710-ui/ai-data-analyst-agent)

---

## ⭐ Support

If this project helped you or you like the idea, consider giving the repository a ⭐ on GitHub.

---

## 📄 License

MIT License.
