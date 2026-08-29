"""
api/main.py
FastAPI backend exposing the AI Data Analyst Agent as a REST API.

Run with:  uvicorn api.main:app --reload
"""

import io
import sys
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# Allow running `uvicorn api.main:app` from the project root
sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.data_loader import load_dataset_from_buffer
from src.agent import DataAnalystAgent

app = FastAPI(
    title="AI Data Analyst Agent API",
    description="Upload a dataset and get automated cleaning, profiling, "
    "metrics, charts, and LLM-generated insights back as JSON.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"status": "ok", "message": "AI Data Analyst Agent API is running."}


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    """
    Upload a CSV/Excel file and receive the full automated analysis:
    profile, cleaning report, metrics, and LLM insights.

    Note: chart objects (Plotly figures) aren't JSON-serializable directly,
    so this endpoint returns everything except the raw chart objects. Use
    the Streamlit app for interactive charts, or extend this endpoint to
    return chart JSON via `fig.to_json()` if you need charts over the API.
    """
    try:
        contents = await file.read()
        df = load_dataset_from_buffer(io.BytesIO(contents), file.filename)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Could not read file: {exc}")

    agent = DataAnalystAgent()
    result = agent.run(df, dataset_name=file.filename, save_outputs=False)

    return {
        "dataset_name": result.dataset_name,
        "profile": result.profile,
        "cleaning_report": result.cleaning_report.to_dict(),
        "metrics": result.metrics,
        "insights": result.insights_text,
        "report_markdown": result.report_md,
        "charts": {name: fig.to_json() for name, fig in result.charts.items()},
    }
