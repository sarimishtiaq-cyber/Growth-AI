

from __future__ import annotations

import html
import os
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

APP_DIR = Path(__file__).resolve().parent
load_dotenv(APP_DIR / ".env", override=True)

from utils.ai_engine import (
    generate_action_plan,
    generate_business_insights,
    generate_problem_solution_analysis,
    generate_swot,
    format_swot_for_display,
    parse_insights_sections,
    parse_swot_cards,
    swot_cards_have_content,
)
from utils.charts import (
    chart_customer_segmentation,
    chart_deal_stage_distribution,
    chart_monthly_trends,
    chart_revenue_distribution,
)
from utils.data_loader import load_uploaded_file
from utils.landing import render_landing_page
from utils.metrics import build_business_summary, compute_kpis
from utils.theme import brand_css

# ---------------------------------------------------------------------------
# Page config & styling
# ---------------------------------------------------------------------------
LOGO_PATH = APP_DIR / "assets" / "logo.png"
SAMPLE_DATA = APP_DIR / "data" / "sample_business_data.csv"

st.set_page_config(
    page_title="GrowthPilot AI",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(brand_css(), unsafe_allow_html=True)


def _gemini_key() -> str:
    return (os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY") or "").strip()


def init_session_state():
    defaults = {
        "page": "landing",
        "df": None,
        "summary": None,
        "insights": None,
        "swot": None,
        "action_plan": None,
        "problem_solution": None,
        "analysis_run": False,
        "file_name": None,
        "load_sample_on_enter": False,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def format_currency(value: float) -> str:
    if value >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"
    if value >= 1_000:
        return f"${value / 1_000:.1f}K"
    return f"${value:,.2f}"


def sidebar():
    with st.sidebar:
        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), width=260)
        else:
            st.markdown(
                '<p style="font-size:1.4rem;font-weight:700;color:#00E5FF;margin:0;">'
                "Growth<span style='color:#fff'>Pilot</span></p>",
                unsafe_allow_html=True,
            )

        key = _gemini_key()
        if key and key != "your_gemini_api_key_here":
            st.success("Gemini API key loaded")
        else:
            st.warning("Add GOOGLE_API_KEY to `.env`")

        api_key_input = st.text_input(
            "Gemini API Key (optional override)",
            value=st.session_state.get("user_gemini_key", key if key != "your_gemini_api_key_here" else ""),
            type="password",
            help="https://aistudio.google.com/apikey",
        )
        if api_key_input.strip():
            os.environ["GOOGLE_API_KEY"] = api_key_input.strip()
            os.environ["GEMINI_API_KEY"] = api_key_input.strip()
            st.session_state["user_gemini_key"] = api_key_input.strip()

        st.markdown(
            '<p class="gp-section-label">Data</p>',
            unsafe_allow_html=True,
        )
        st.subheader("Upload Dataset")
        uploaded = st.file_uploader(
            "CSV or Excel file",
            type=["csv", "xlsx", "xls"],
            help="Upload sales, CRM, or revenue data.",
        )

        if uploaded is not None:
            df, err = load_uploaded_file(uploaded)
            if err:
                st.error(err)
            else:
                st.session_state["df"] = df
                st.session_state["file_name"] = uploaded.name
                st.session_state["summary"] = build_business_summary(df)
                st.success(f"Loaded **{uploaded.name}** ({len(df):,} rows)")

        if SAMPLE_DATA.exists():
            if st.button("Load sample dataset", use_container_width=True):
                df = pd.read_csv(SAMPLE_DATA)
                st.session_state["df"] = df
                st.session_state["file_name"] = "sample_business_data.csv"
                st.session_state["summary"] = build_business_summary(df)
                st.rerun()

        st.markdown(
            '<p class="gp-section-label">AI Analysis</p>',
            unsafe_allow_html=True,
        )
        generate = st.button(
            "Generate Analysis",
            type="primary",
            use_container_width=True,
            disabled=st.session_state.get("df") is None,
        )

        if generate:
            if st.session_state["df"] is None:
                st.warning("Upload a dataset first.")
            else:
                run_ai_analysis()

        st.caption("Powered by Google Gemini")

        if st.button("← Back to Home", use_container_width=True):
            st.session_state["page"] = "landing"
            st.rerun()


def run_ai_analysis():
    key = _gemini_key()
    if not key or key == "your_gemini_api_key_here":
        st.error("Add your Gemini API key to `.env` or the sidebar field.")
        return

    summary = st.session_state.get("summary")
    if not summary and st.session_state.get("df") is not None:
        summary = build_business_summary(st.session_state["df"])
        st.session_state["summary"] = summary

    with st.spinner("Consulting with Gemini AI…"):
        insights, err1 = generate_business_insights(summary)
        swot, err2 = generate_swot(summary)
        plan, err3 = generate_action_plan(summary)
        ps, err4 = generate_problem_solution_analysis(summary)

    errors = [e for e in (err1, err2, err3, err4) if e]
    if errors:
        st.error(errors[0])
        if len(errors) > 1:
            with st.expander("Additional errors"):
                for e in errors[1:]:
                    st.write(e)

    if not err1:
        st.session_state["insights"] = insights
    if not err2:
        st.session_state["swot"] = swot
    if not err3:
        st.session_state["action_plan"] = plan
    if not err4:
        st.session_state["problem_solution"] = ps

    st.session_state["analysis_run"] = True
    st.rerun()


def render_header():
    st.markdown(
        """
        <div class="gp-hero">
            <p class="gp-hero-title">
                <span>Growth</span>Pilot AI
            </p>
            <p class="gp-hero-sub">
                <span class="gp-dot"></span>
                AI-Powered Business Insights &amp; Strategy Generator
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _section(title: str) -> None:
    st.markdown(
        f'<h3 style="color:#F0F9FA;font-weight:600;margin:1.25rem 0 0.65rem 0;'
        f'letter-spacing:-0.02em;">{html.escape(title)}</h3>',
        unsafe_allow_html=True,
    )


def tab_dashboard():
    df = st.session_state.get("df")
    if df is None:
        st.info("Upload a business dataset from the sidebar to view the dashboard.")
        return

    _section("Overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Rows", f"{len(df):,}")
    c2.metric("Columns", len(df.columns))
    c3.metric("File", st.session_state.get("file_name", "—"))

    st.dataframe(df.head(100), use_container_width=True, height=320)

    kpis = compute_kpis(df)
    for w in kpis.get("warnings", []):
        st.warning(w)

    _section("Key Performance Indicators")
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Total Revenue", format_currency(kpis["total_revenue"]))
    k2.metric("Total Customers", f"{kpis['total_customers']:,}")
    k3.metric("Total Deals", f"{kpis['total_deals']:,}")
    k4.metric("Conversion Rate", f"{kpis['conversion_rate']:.1f}%")
    k5.metric("Avg Deal Size", format_currency(kpis["average_deal_size"]))

    _section("Visual Analytics")
    r1c1, r1c2 = st.columns(2)
    with r1c1:
        st.plotly_chart(chart_revenue_distribution(df), use_container_width=True)
    with r1c2:
        st.plotly_chart(chart_deal_stage_distribution(df), use_container_width=True)

    r2c1, r2c2 = st.columns(2)
    with r2c1:
        st.plotly_chart(chart_customer_segmentation(df), use_container_width=True)
    with r2c2:
        st.plotly_chart(chart_monthly_trends(df), use_container_width=True)


def tab_ai_insights():
    if not st.session_state.get("analysis_run"):
        st.info("Click **Generate Analysis** in the sidebar to run AI insights.")
        return

    insights = st.session_state.get("insights")
    if not insights:
        st.warning("Business insights were not generated. Check your API key and try again.")
        return

    st.subheader("AI Business Consultant Report")
    sections = parse_insights_sections(insights)
    for title, body in sections.items():
        with st.expander(title, expanded=title.lower().startswith("executive")):
            st.markdown(body)

    st.divider()
    st.subheader("Problem → Cause → Solution")
    ps = st.session_state.get("problem_solution")
    if ps:
        safe_ps = html.escape(ps).replace("\n", "<br>")
        st.markdown(
            f'<div class="gp-insight-panel">{safe_ps}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.caption("Root cause analysis not available.")


def tab_swot():
    if not st.session_state.get("analysis_run"):
        st.info("Click **Generate Analysis** in the sidebar to generate SWOT.")
        return

    swot_text = st.session_state.get("swot")
    if not swot_text:
        st.warning("SWOT was not generated. Check your API key and run **Generate Analysis** again.")
        return

    st.subheader("SWOT Analysis")
    cards = parse_swot_cards(swot_text)

    if not swot_cards_have_content(cards):
        st.markdown(swot_text)
        with st.expander("View raw SWOT output", expanded=True):
            st.markdown(swot_text)
        return

    row1c1, row1c2 = st.columns(2)
    with row1c1:
        with st.container(border=True):
            st.markdown("#### :green[Strengths]")
            st.markdown(cards["Strengths"])
    with row1c2:
        with st.container(border=True):
            st.markdown("#### :red[Weaknesses]")
            st.markdown(cards["Weaknesses"])

    row2c1, row2c2 = st.columns(2)
    with row2c1:
        with st.container(border=True):
            st.markdown("#### :blue[Opportunities]")
            st.markdown(cards["Opportunities"])
    with row2c2:
        with st.container(border=True):
            st.markdown("#### :orange[Threats]")
            st.markdown(cards["Threats"])

    with st.expander("View raw SWOT output"):
        st.markdown(format_swot_for_display(cards) or swot_text)


def tab_action_plan():
    if not st.session_state.get("analysis_run"):
        st.info("Click **Generate Analysis** to generate the 30-day plan.")
        return

    plan = st.session_state.get("action_plan")
    if not plan:
        st.warning("Action plan was not generated.")
        return

    st.subheader("30-Day Business Improvement Plan")
    st.markdown(plan)


def _maybe_load_sample_on_enter():
    if st.session_state.pop("load_sample_on_enter", False) and SAMPLE_DATA.exists():
        df = pd.read_csv(SAMPLE_DATA)
        st.session_state["df"] = df
        st.session_state["file_name"] = "sample_business_data.csv"
        st.session_state["summary"] = build_business_summary(df)


def render_app():
    sidebar()
    render_header()

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Dashboard", "AI Insights", "SWOT Analysis", "Action Plan"]
    )
    with tab1:
        tab_dashboard()
    with tab2:
        tab_ai_insights()
    with tab3:
        tab_swot()
    with tab4:
        tab_action_plan()


def main():
    init_session_state()

    if st.session_state.get("page", "landing") == "landing":
        render_landing_page(LOGO_PATH)
        return

    _maybe_load_sample_on_enter()
    render_app()


if __name__ == "__main__":
    main()
