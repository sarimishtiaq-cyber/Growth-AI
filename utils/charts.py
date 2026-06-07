"""Plotly visualizations for the GrowthPilot dashboard."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.metrics import detect_columns, _numeric_series
from utils.theme import CYAN, CYAN_BRIGHT, TEXT_MUTED, apply_plotly_theme

CYAN_SCALE = ["#0096B8", "#00B4D8", "#00E5FF", "#22D3EE", "#67E8F9"]


def _themed(fig: go.Figure, height: int = 380) -> go.Figure:
    fig.update_layout(height=height, showlegend=False)
    return apply_plotly_theme(fig)


def _empty_figure(title: str, message: str) -> go.Figure:
    fig = go.Figure()
    fig.add_annotation(
        text=message,
        xref="paper",
        yref="paper",
        x=0.5,
        y=0.5,
        showarrow=False,
        font=dict(size=14, color=TEXT_MUTED),
    )
    fig.update_layout(
        title=title,
        height=380,
        margin=dict(l=40, r=40, t=60, b=40),
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
    )
    return _themed(fig)


def chart_revenue_distribution(df: pd.DataFrame) -> go.Figure:
    mapping = detect_columns(df)
    col = mapping["revenue"]
    if not col:
        return _empty_figure(
            "Revenue Distribution",
            "No revenue column found. Add a column named Revenue, Sales, or Amount.",
        )
    values = _numeric_series(df, col)
    if values.empty:
        return _empty_figure("Revenue Distribution", "Revenue data is not numeric.")
    fig = px.histogram(
        x=values,
        nbins=min(30, max(10, len(values) // 5)),
        labels={"x": col, "y": "Count"},
        title="Revenue Distribution",
        color_discrete_sequence=[CYAN],
    )
    return _themed(fig)


def chart_deal_stage_distribution(df: pd.DataFrame) -> go.Figure:
    mapping = detect_columns(df)
    col = mapping["stage"] or mapping["deal"]
    if not col:
        return _empty_figure(
            "Deal Stage Distribution",
            "No stage/status column found.",
        )
    counts = df[col].astype(str).value_counts().reset_index()
    counts.columns = ["Stage", "Count"]
    fig = px.bar(
        counts,
        x="Stage",
        y="Count",
        title="Deal Stage Distribution",
        color="Count",
        color_continuous_scale=[[0, "#0096B8"], [1, CYAN_BRIGHT]],
    )
    fig.update_xaxes(tickangle=-35)
    return _themed(fig)


def chart_customer_segmentation(df: pd.DataFrame) -> go.Figure:
    mapping = detect_columns(df)
    col = mapping["segment"] or mapping["customer"]
    if not col:
        return _empty_figure(
            "Customer Segmentation",
            "No segment or customer column found.",
        )
    counts = df[col].astype(str).value_counts().head(10).reset_index()
    counts.columns = ["Segment", "Count"]
    fig = px.pie(
        counts,
        names="Segment",
        values="Count",
        title="Customer Segmentation",
        hole=0.45,
        color_discrete_sequence=CYAN_SCALE,
    )
    return _themed(fig)


def chart_monthly_trends(df: pd.DataFrame) -> go.Figure:
    mapping = detect_columns(df)
    date_col = mapping["date"]
    revenue_col = mapping["revenue"]

    if not date_col:
        return _empty_figure(
            "Monthly Trends",
            "No date column found. Add Date or Created columns.",
        )

    work = df.copy()
    work["_parsed_date"] = pd.to_datetime(work[date_col], errors="coerce")
    work = work.dropna(subset=["_parsed_date"])
    if work.empty:
        return _empty_figure("Monthly Trends", "Could not parse dates.")

    work["_month"] = work["_parsed_date"].dt.to_period("M").astype(str)

    if revenue_col:
        work["_revenue"] = pd.to_numeric(work[revenue_col], errors="coerce")
        monthly = work.groupby("_month")["_revenue"].sum().reset_index()
        monthly.columns = ["Month", "Revenue"]
        fig = px.line(
            monthly,
            x="Month",
            y="Revenue",
            markers=True,
            title="Monthly Revenue Trends",
            color_discrete_sequence=[CYAN_BRIGHT],
        )
    else:
        monthly = work.groupby("_month").size().reset_index(name="Records")
        monthly.columns = ["Month", "Records"]
        fig = px.line(
            monthly,
            x="Month",
            y="Records",
            markers=True,
            title="Monthly Activity Trends",
            color_discrete_sequence=[CYAN],
        )

    fig.update_traces(line=dict(width=3), marker=dict(size=8))
    fig.update_xaxes(tickangle=-35)
    return _themed(fig)
