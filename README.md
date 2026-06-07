# GrowthPilot AI

AI-Powered Business Insights & Strategy Generator — a Streamlit dashboard that turns CSV/Excel business data into KPIs, visualizations, and Gemini-powered consulting reports.

## Quick start

```bash
cd GrowthPilotAI
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Add your Google Gemini API key to `.env`:

```
GOOGLE_API_KEY=your_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Get a free key: https://aistudio.google.com/apikey

Run the app:

```bash
streamlit run app.py
```

## Features

- **Dashboard**: KPI cards, dataset preview, Plotly charts
- **AI Insights**: Executive summary, risks, recommendations, root-cause analysis
- **SWOT**: Four-quadrant strategic analysis
- **Action Plan**: 30-day improvement roadmap

## Sample data

Use **Load sample dataset** in the sidebar or upload `data/sample_business_data.csv`.
