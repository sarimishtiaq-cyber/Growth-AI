"""Professional marketing landing page for GrowthPilot AI."""

from __future__ import annotations

import base64
from pathlib import Path

import streamlit as st

from utils.theme import (
    ACCENT_GLOW,
    BG,
    BG_CARD,
    BORDER,
    CYAN,
    CYAN_BRIGHT,
    TEXT,
    TEXT_MUTED,
)


def _logo_data_uri(logo_path: Path) -> str:
    if not logo_path.exists():
        return ""
    encoded = base64.b64encode(logo_path.read_bytes()).decode()
    return f"data:image/png;base64,{encoded}"


def landing_css() -> str:
    return f"""
<style>
    [data-testid="stSidebar"] {{ display: none !important; }}
    [data-testid="collapsedControl"] {{ display: none !important; }}
    .block-container {{
        padding-top: 0 !important;
        max-width: 1180px !important;
        padding-bottom: 3rem;
    }}
    footer {{ visibility: hidden; }}

    /* Hide Streamlit chrome on landing (Deploy menu, header bar) */
    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    #MainMenu {{
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
        min-height: 0 !important;
    }}

    .lp-wrap {{ color: {TEXT}; }}

    .lp-nav-divider {{
        border: none;
        border-top: 1px solid {BORDER};
        margin: 0.5rem 0 2rem 0;
    }}

    .lp-nav-logo img {{
        height: 160px !important;
        width: auto !important;
        max-width: 100% !important;
        min-width: 320px;
        object-fit: contain !important;
        display: block !important;
        margin: 0 !important;
    }}

    .lp-nav-links {{
        display: flex !important;
        flex-direction: row !important;
        justify-content: flex-end !important;
        align-items: center !important;
        gap: 2.25rem !important;
        width: 100%;
        margin: 0;
        padding: 0.5rem 0;
    }}
    .lp-nav-links span {{
        color: {TEXT_MUTED};
        font-size: 0.95rem;
        font-weight: 500;
        letter-spacing: 0.02em;
        white-space: nowrap;
    }}

    .lp-hero {{
        display: grid;
        grid-template-columns: 1.1fr 0.9fr;
        gap: 2.5rem;
        align-items: center;
        padding: 2rem 0 3.5rem 0;
    }}
    @media (max-width: 900px) {{
        .lp-hero {{ grid-template-columns: 1fr; }}
    }}

    .lp-badge {{
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.35rem 0.85rem;
        border-radius: 999px;
        border: 1px solid {BORDER};
        background: {BG_CARD};
        color: {CYAN_BRIGHT};
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-bottom: 1.25rem;
    }}
    .lp-badge-dot {{
        width: 7px; height: 7px; border-radius: 50%;
        background: {CYAN_BRIGHT};
        box-shadow: 0 0 10px {ACCENT_GLOW};
    }}

    .lp-h1 {{
        font-size: clamp(2.2rem, 4.5vw, 3.35rem);
        font-weight: 700;
        line-height: 1.08;
        letter-spacing: -0.04em;
        margin: 0 0 1rem 0;
        color: {TEXT};
    }}
    .lp-h1 em {{
        font-style: normal;
        color: {CYAN_BRIGHT};
    }}

    .lp-lead {{
        font-size: 1.1rem;
        line-height: 1.65;
        color: {TEXT_MUTED};
        max-width: 34rem;
        margin: 0 0 1.75rem 0;
    }}

    .lp-hero-visual {{
        position: relative;
        border-radius: 20px;
        padding: 1.5rem;
        background: radial-gradient(ellipse at 30% 20%, rgba(0,229,255,0.12), transparent 55%),
                    {BG_CARD};
        border: 1px solid {BORDER};
        box-shadow: 0 24px 80px rgba(0,0,0,0.55);
    }}
    .lp-hero-visual img {{
        width: 100%;
        max-height: 220px;
        object-fit: contain;
        background: transparent;
        padding: 0;
    }}
    .lp-glow {{
        position: absolute;
        inset: -40px;
        background: radial-gradient(circle at 70% 30%, {ACCENT_GLOW}, transparent 60%);
        pointer-events: none;
        z-index: -1;
    }}

    .lp-stats {{
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin: 0 0 3.5rem 0;
    }}
    @media (max-width: 800px) {{
        .lp-stats {{ grid-template-columns: repeat(2, 1fr); }}
    }}
    .lp-stat {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 14px;
        padding: 1.1rem 1.25rem;
        text-align: center;
    }}
    .lp-stat strong {{
        display: block;
        font-size: 1.5rem;
        color: {CYAN_BRIGHT};
        font-weight: 700;
    }}
    .lp-stat span {{ font-size: 0.8rem; color: {TEXT_MUTED}; text-transform: uppercase; letter-spacing: 0.06em; }}

    .lp-section {{
        margin-bottom: 3.5rem;
    }}
    .lp-section-head {{
        text-align: center;
        max-width: 640px;
        margin: 0 auto 2rem auto;
    }}
    .lp-section-head h2 {{
        font-size: 1.85rem;
        font-weight: 700;
        letter-spacing: -0.03em;
        margin: 0 0 0.6rem 0;
        color: {TEXT};
    }}
    .lp-section-head p {{ color: {TEXT_MUTED}; margin: 0; line-height: 1.6; }}

    .lp-features {{
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1.25rem;
    }}
    @media (max-width: 900px) {{
        .lp-features {{ grid-template-columns: 1fr; }}
    }}
    .lp-feature {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 1.35rem 1.4rem;
        transition: border-color 0.2s, transform 0.2s;
    }}
    .lp-feature:hover {{
        border-color: {CYAN};
        transform: translateY(-2px);
    }}
    .lp-feature-icon {{
        font-size: 1.5rem;
        margin-bottom: 0.75rem;
    }}
    .lp-feature h3 {{
        font-size: 1rem;
        margin: 0 0 0.45rem 0;
        color: {CYAN_BRIGHT};
    }}
    .lp-feature p {{ margin: 0; font-size: 0.88rem; color: {TEXT_MUTED}; line-height: 1.55; }}

    .lp-steps {{
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1.25rem;
        counter-reset: step;
    }}
    @media (max-width: 800px) {{
        .lp-steps {{ grid-template-columns: 1fr; }}
    }}
    .lp-step {{
        background: linear-gradient(180deg, {BG_CARD} 0%, {BG} 100%);
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 1.5rem;
        position: relative;
    }}
    .lp-step-num {{
        width: 36px; height: 36px;
        border-radius: 10px;
        background: linear-gradient(135deg, {CYAN}, {CYAN_BRIGHT});
        color: #000;
        font-weight: 700;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 1rem;
    }}
    .lp-step h3 {{ margin: 0 0 0.4rem 0; font-size: 1.05rem; }}
    .lp-step p {{ margin: 0; color: {TEXT_MUTED}; font-size: 0.9rem; line-height: 1.55; }}

    .lp-cta-band {{
        text-align: center;
        padding: 2.75rem 2rem;
        border-radius: 20px;
        background: linear-gradient(135deg, rgba(0,180,216,0.15) 0%, {BG_CARD} 50%, {BG} 100%);
        border: 1px solid {BORDER};
        margin-bottom: 2rem;
    }}
    .lp-cta-band h2 {{ margin: 0 0 0.5rem 0; font-size: 1.75rem; }}
    .lp-cta-band p {{ color: {TEXT_MUTED}; margin: 0 0 0 0; }}

    .lp-footer {{
        text-align: center;
        padding-top: 2rem;
        border-top: 1px solid {BORDER};
        color: {TEXT_MUTED};
        font-size: 0.82rem;
    }}
    .lp-footer strong {{ color: {CYAN_BRIGHT}; }}

    div[data-testid="column"] .stButton > button {{
        width: 100%;
    }}
</style>
"""


def _render_landing_nav(logo_path: Path) -> None:
    """Top navigation using Streamlit columns for reliable alignment."""
    col_logo, col_mid, col_links = st.columns(
        [2.2, 0.4, 1.4], vertical_alignment="center"
    )
    with col_logo:
        logo_uri = _logo_data_uri(logo_path)
        if logo_uri:
            st.markdown(
                f'<div class="lp-nav-logo">'
                f'<img src="{logo_uri}" alt="GrowthPilot AI" />'
                f"</div>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<p style="font-size:1.75rem;font-weight:700;color:#00E5FF;margin:0;">'
                "GrowthPilot AI</p>",
                unsafe_allow_html=True,
            )
    with col_mid:
        st.empty()
    with col_links:
        st.markdown(
            """
            <div class="lp-nav-links">
              <span>Features</span>
              <span>How it works</span>
              <span>Platform</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown('<hr class="lp-nav-divider" />', unsafe_allow_html=True)


def render_landing_page(logo_path: Path) -> None:
    """Full-width marketing landing; sets page=app via sidebar buttons below HTML."""
    st.markdown(landing_css(), unsafe_allow_html=True)
    _render_landing_nav(logo_path)

    logo_uri = _logo_data_uri(logo_path)
    if logo_uri:
        logo_hero = f'<img src="{logo_uri}" alt="GrowthPilot AI" />'
    else:
        logo_hero = '<div style="padding:3rem;text-align:center;color:#8BA4A8;">GrowthPilot AI</div>'

    st.markdown(
        f"""
<div class="lp-wrap">
  <section class="lp-hero">
    <div>
      <div class="lp-badge"><span class="lp-badge-dot"></span> AI Business Consultant</div>
      <h1 class="lp-h1">Turn raw business data into <em>board-ready strategy</em></h1>
      <p class="lp-lead">
        GrowthPilot AI analyzes your CSV or Excel files and delivers KPIs, visual analytics,
        executive insights, SWOT analysis, and a 30-day action plan — powered by Google Gemini.
      </p>
    </div>
    <div class="lp-hero-visual">
      <div class="lp-glow"></div>
      {logo_hero}
    </div>
  </section>

  <div class="lp-stats">
    <div class="lp-stat"><strong>10+</strong><span>Insight modules</span></div>
    <div class="lp-stat"><strong>4</strong><span>Interactive charts</span></div>
    <div class="lp-stat"><strong>30</strong><span>Day action plan</span></div>
    <div class="lp-stat"><strong>AI</strong><span>Gemini powered</span></div>
  </div>

  <section class="lp-section" id="features">
    <div class="lp-section-head">
      <h2>Everything your leadership team needs</h2>
      <p>One upload. Automated analytics and consultant-grade narratives in minutes.</p>
    </div>
    <div class="lp-features">
      <div class="lp-feature"><div class="lp-feature-icon">📊</div><h3>Live Dashboard</h3><p>Revenue, customers, deals, conversion rate, and deal size at a glance.</p></div>
      <div class="lp-feature"><div class="lp-feature-icon">📈</div><h3>Visual Analytics</h3><p>Interactive Plotly charts for revenue, pipeline stages, segments, and trends.</p></div>
      <div class="lp-feature"><div class="lp-feature-icon">🧠</div><h3>AI Insights</h3><p>Executive summary, risks, opportunities, and strategic recommendations.</p></div>
      <div class="lp-feature"><div class="lp-feature-icon">🔍</div><h3>Root Cause Analysis</h3><p>Problem → Cause → Solution framework for operational fixes.</p></div>
      <div class="lp-feature"><div class="lp-feature-icon">⚖️</div><h3>SWOT Analysis</h3><p>Strengths, weaknesses, opportunities, and threats from your data.</p></div>
      <div class="lp-feature"><div class="lp-feature-icon">🗓️</div><h3>30-Day Action Plan</h3><p>Week-by-week objectives and tasks your team can execute immediately.</p></div>
    </div>
  </section>

  <section class="lp-section" id="how">
    <div class="lp-section-head">
      <h2>How it works</h2>
      <p>Three steps from spreadsheet to strategy.</p>
    </div>
    <div class="lp-steps">
      <div class="lp-step"><div class="lp-step-num">1</div><h3>Upload your data</h3><p>Import CSV or Excel — sales, CRM, or revenue exports work out of the box.</p></div>
      <div class="lp-step"><div class="lp-step-num">2</div><h3>Generate analysis</h3><p>AI summarizes your metrics securely and builds consultant-level reports.</p></div>
      <div class="lp-step"><div class="lp-step-num">3</div><h3>Act on insights</h3><p>Share dashboards, SWOT, insights, and the 30-day plan with stakeholders.</p></div>
    </div>
  </section>

  <section class="lp-cta-band">
    <h2>Ready to pilot your next growth decision?</h2>
    <p>Launch the workspace — add your Gemini API key in `.env`.</p>
  </section>

  <footer class="lp-footer">
    <strong>GrowthPilot AI</strong> · AI-Powered Business Insights & Strategy Generator<br/>
    Built for BizTech & final-year analytics projects
  </footer>
</div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height:1.25rem'></div>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        if st.button("Get Started →", type="primary", use_container_width=True):
            st.session_state["page"] = "app"
            st.rerun()
    with c2:
        if st.button("Try Live Demo", use_container_width=True):
            st.session_state["page"] = "app"
            st.session_state["load_sample_on_enter"] = True
            st.rerun()
    with c3:
        st.markdown(
            f'<p style="text-align:center;color:{TEXT_MUTED};font-size:0.85rem;margin:0.6rem 0 0 0;">'
            "CSV · XLSX · Secure summary-only AI</p>",
            unsafe_allow_html=True,
        )
