"""GrowthPilot brand theme — cyan on black, minimal vibrant UI."""

# Brand palette (from logo)
CYAN = "#00B4D8"
CYAN_BRIGHT = "#00E5FF"
CYAN_DIM = "#0096B8"
BLACK = "#000000"
BG = "#0A0A0B"
BG_ELEVATED = "#111113"
BG_CARD = "#141416"
BORDER = "#1E2A2E"
TEXT = "#F0F9FA"
TEXT_MUTED = "#8BA4A8"
ACCENT_GLOW = "rgba(0, 180, 216, 0.35)"

PLOTLY_LAYOUT = dict(
    paper_bgcolor=BG_CARD,
    plot_bgcolor=BG_CARD,
    font=dict(color=TEXT, family="Inter, Segoe UI, sans-serif"),
    title_font=dict(color=CYAN_BRIGHT, size=16),
    colorway=[CYAN, CYAN_BRIGHT, "#22D3EE", "#67E8F9", "#0891B2"],
    margin=dict(l=24, r=24, t=48, b=24),
    xaxis=dict(
        gridcolor=BORDER,
        linecolor=BORDER,
        zerolinecolor=BORDER,
    ),
    yaxis=dict(
        gridcolor=BORDER,
        linecolor=BORDER,
        zerolinecolor=BORDER,
    ),
    legend=dict(bgcolor="rgba(0,0,0,0)"),
)


def apply_plotly_theme(fig):
    fig.update_layout(**PLOTLY_LAYOUT)
    fig.update_layout(
        hoverlabel=dict(bgcolor=BG_ELEVATED, font_color=TEXT, bordercolor=CYAN),
    )
    return fig


def brand_css() -> str:
  return f"""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">

<style>
    :root {{
        --gp-cyan: {CYAN};
        --gp-cyan-bright: {CYAN_BRIGHT};
        --gp-bg: {BG};
        --gp-card: {BG_CARD};
        --gp-border: {BORDER};
        --gp-text: {TEXT};
        --gp-muted: {TEXT_MUTED};
    }}

    .stApp {{
        background: {BG};
        color: {TEXT};
        font-family: 'Inter', 'Segoe UI', sans-serif;
    }}

    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {BLACK} 0%, {BG_ELEVATED} 100%);
        border-right: 1px solid {BORDER};
    }}

    [data-testid="stSidebar"] * {{
        color: {TEXT} !important;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    .block-container {{
        padding-top: 1.5rem;
        max-width: 1400px;
    }}

    h1, h2, h3, [data-testid="stMarkdownContainer"] h1,
    [data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3 {{
        color: {TEXT} !important;
        font-weight: 600;
        letter-spacing: -0.02em;
    }}

  .gp-hero {{
        padding: 0.5rem 0 1.25rem 0;
        border-bottom: 1px solid {BORDER};
        margin-bottom: 1rem;
    }}

    .gp-hero-title {{
        font-size: 1.75rem;
        font-weight: 700;
        color: {TEXT};
        margin: 0;
        letter-spacing: -0.03em;
    }}

    .gp-hero-title span {{
        color: {CYAN_BRIGHT};
    }}

    .gp-hero-sub {{
        font-size: 0.95rem;
        color: {TEXT_MUTED};
        margin: 0.35rem 0 0 0;
    }}

    .gp-dot {{
        display: inline-block;
        width: 6px;
        height: 6px;
        background: {CYAN_BRIGHT};
        border-radius: 50%;
        margin: 0 6px;
        box-shadow: 0 0 8px {ACCENT_GLOW};
        vertical-align: middle;
    }}

    div[data-testid="stMetric"] {{
        background: {BG_CARD};
        padding: 1rem 1.1rem;
        border-radius: 14px;
        border: 1px solid {BORDER};
        box-shadow: 0 0 0 1px rgba(0, 229, 255, 0.04);
        transition: border-color 0.2s ease;
    }}

    div[data-testid="stMetric"]:hover {{
        border-color: {CYAN_DIM};
    }}

    div[data-testid="stMetric"] label {{
        color: {TEXT_MUTED} !important;
        font-size: 0.8rem !important;
        text-transform: uppercase;
        letter-spacing: 0.06em;
    }}

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
        color: {CYAN_BRIGHT} !important;
        font-weight: 700 !important;
    }}

    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
        background: transparent;
        border-bottom: 1px solid {BORDER};
    }}

    .stTabs [data-baseweb="tab"] {{
        background: transparent;
        color: {TEXT_MUTED};
        border-radius: 8px 8px 0 0;
        padding: 10px 20px;
        font-weight: 500;
    }}

    .stTabs [aria-selected="true"] {{
        background: {BG_CARD} !important;
        color: {CYAN_BRIGHT} !important;
        border-bottom: 2px solid {CYAN} !important;
    }}

    .stButton > button[kind="primary"] {{
        background: linear-gradient(135deg, {CYAN} 0%, {CYAN_BRIGHT} 100%);
        color: {BLACK};
        border: none;
        font-weight: 600;
        border-radius: 10px;
        box-shadow: 0 4px 20px {ACCENT_GLOW};
    }}

    .stButton > button[kind="primary"]:hover {{
        box-shadow: 0 6px 28px {ACCENT_GLOW};
        filter: brightness(1.08);
    }}

    .stButton > button[kind="secondary"] {{
        background: {BG_CARD};
        color: {CYAN_BRIGHT};
        border: 1px solid {BORDER};
        border-radius: 10px;
    }}

    [data-testid="stFileUploader"] {{
        background: {BG_CARD};
        border: 1px dashed {CYAN_DIM};
        border-radius: 12px;
        padding: 0.5rem;
    }}

    .stDataFrame, [data-testid="stDataFrame"] {{
        border: 1px solid {BORDER};
        border-radius: 12px;
        overflow: hidden;
    }}

    details[data-testid="stExpander"] {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 12px;
    }}

    .gp-section-label {{
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        color: {CYAN};
        margin-bottom: 0.5rem;
    }}

    .swot-card {{
        background: {BG_CARD};
        border-radius: 14px;
        padding: 1.35rem 1.4rem;
        border: 1px solid {BORDER};
        border-top: 3px solid {CYAN};
        min-height: 200px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
    }}

    .swot-card h4 {{
        margin-top: 0;
        color: {CYAN_BRIGHT} !important;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }}

    .swot-card .swot-body {{
        color: {TEXT};
        font-size: 0.92rem;
        line-height: 1.55;
    }}

    .swot-s {{ border-top-color: {CYAN_BRIGHT}; }}
    .swot-w {{ border-top-color: #FF6B6B; }}
    .swot-o {{ border-top-color: #4ECDC4; }}
    .swot-t {{ border-top-color: #FFE66D; }}

    .gp-insight-panel {{
        background: {BG_CARD};
        border-left: 3px solid {CYAN};
        padding: 1rem 1.25rem;
        border-radius: 0 12px 12px 0;
        margin: 0.5rem 0;
    }}

    hr {{
        border-color: {BORDER} !important;
        opacity: 1;
    }}

    .stAlert {{
        border-radius: 10px;
    }}
</style>
"""
