"""KPI computation and business summary for AI prompts."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Tuple

import pandas as pd

# Column name patterns (case-insensitive)
REVENUE_PATTERNS = [
    r"revenue",
    r"sales",
    r"amount",
    r"deal.?value",
    r"total",
    r"price",
    r"value",
]
CUSTOMER_PATTERNS = [r"customer", r"client", r"account", r"buyer"]
DEAL_PATTERNS = [r"deal", r"opportunit", r"order", r"transaction"]
STAGE_PATTERNS = [r"stage", r"status", r"pipeline", r"phase"]
SEGMENT_PATTERNS = [r"segment", r"category", r"type", r"region", r"industry", r"tier"]
DATE_PATTERNS = [r"date", r"created", r"closed", r"month", r"period", r"timestamp"]


def _match_column(columns: List[str], patterns: List[str]) -> Optional[str]:
    for col in columns:
        col_lower = col.lower().replace(" ", "_")
        for pat in patterns:
            if re.search(pat, col_lower):
                return col
    return None


def detect_columns(df: pd.DataFrame) -> Dict[str, Optional[str]]:
    cols = list(df.columns)
    return {
        "revenue": _match_column(cols, REVENUE_PATTERNS),
        "customer": _match_column(cols, CUSTOMER_PATTERNS),
        "deal": _match_column(cols, DEAL_PATTERNS),
        "stage": _match_column(cols, STAGE_PATTERNS),
        "segment": _match_column(cols, SEGMENT_PATTERNS),
        "date": _match_column(cols, DATE_PATTERNS),
    }


def _numeric_series(df: pd.DataFrame, col: Optional[str]) -> pd.Series:
    if col is None or col not in df.columns:
        return pd.Series(dtype=float)
    return pd.to_numeric(df[col], errors="coerce").dropna()


def compute_kpis(df: pd.DataFrame) -> Dict[str, Any]:
    """Compute dashboard KPIs with sensible fallbacks."""
    mapping = detect_columns(df)
    revenue_col = mapping["revenue"]
    customer_col = mapping["customer"]
    deal_col = mapping["deal"]
    stage_col = mapping["stage"]

    revenue = _numeric_series(df, revenue_col)
    total_revenue = float(revenue.sum()) if len(revenue) else 0.0

    if customer_col and customer_col in df.columns:
        total_customers = int(df[customer_col].nunique())
    else:
        total_customers = int(len(df))

    if deal_col and deal_col in df.columns:
        total_deals = int(df[deal_col].nunique())
    else:
        total_deals = int(len(df))

    won_keywords = {"won", "closed won", "closed", "success", "completed", "converted"}
    if stage_col and stage_col in df.columns:
        stages = df[stage_col].astype(str).str.lower().str.strip()
        won_mask = stages.apply(
            lambda s: any(k in s for k in won_keywords)
        )
        conversion_rate = (
            float(won_mask.sum() / len(df) * 100) if len(df) else 0.0
        )
    else:
        conversion_rate = (
            float(min(100.0, (total_deals / max(total_customers, 1)) * 100))
            if total_customers
            else 0.0
        )

    avg_deal_size = (
        float(total_revenue / max(total_deals, 1)) if total_deals else 0.0
    )

    return {
        "total_revenue": total_revenue,
        "total_customers": total_customers,
        "total_deals": total_deals,
        "conversion_rate": round(conversion_rate, 2),
        "average_deal_size": round(avg_deal_size, 2),
        "column_mapping": mapping,
        "revenue_column_found": revenue_col is not None,
        "warnings": _build_warnings(mapping),
    }


def _build_warnings(mapping: Dict[str, Optional[str]]) -> List[str]:
    warnings = []
    if not mapping["revenue"]:
        warnings.append(
            "No revenue column detected. KPIs use best-effort estimates; "
            "name a column with 'revenue', 'sales', or 'amount' for accuracy."
        )
    return warnings


def build_business_summary(df: pd.DataFrame) -> str:
    """Structured text summary for Gemini (no raw rows)."""
    kpis = compute_kpis(df)
    mapping = kpis["column_mapping"]
    lines = [
        "=== BUSINESS DATA SUMMARY ===",
        f"Records: {len(df)}",
        f"Columns: {len(df.columns)} ({', '.join(df.columns[:15])}"
        f"{'...' if len(df.columns) > 15 else ''})",
        "",
        "--- KPIs ---",
        f"Total Revenue: {kpis['total_revenue']:,.2f}",
        f"Total Customers (unique): {kpis['total_customers']:,}",
        f"Total Deals: {kpis['total_deals']:,}",
        f"Conversion Rate: {kpis['conversion_rate']:.2f}%",
        f"Average Deal Size: {kpis['average_deal_size']:,.2f}",
    ]

    revenue_col = mapping["revenue"]
    if revenue_col:
        rev = _numeric_series(df, revenue_col)
        if len(rev):
            lines.extend(
                [
                    "",
                    "--- Revenue Statistics ---",
                    f"Mean: {rev.mean():,.2f}",
                    f"Median: {rev.median():,.2f}",
                    f"Min: {rev.min():,.2f}",
                    f"Max: {rev.max():,.2f}",
                    f"Std Dev: {rev.std():,.2f}",
                ]
            )

    customer_col = mapping["customer"]
    if customer_col:
        lines.extend(
            [
                "",
                "--- Customer Statistics ---",
                f"Unique customers: {df[customer_col].nunique()}",
            ]
        )
        top = df[customer_col].value_counts().head(5)
        lines.append("Top customers by record count:")
        for name, count in top.items():
            lines.append(f"  - {name}: {count}")

    stage_col = mapping["stage"]
    if stage_col:
        lines.extend(["", "--- Deal / Stage Distribution ---"])
        for stage, count in df[stage_col].value_counts().head(8).items():
            pct = count / len(df) * 100
            lines.append(f"  - {stage}: {count} ({pct:.1f}%)")

    segment_col = mapping["segment"]
    if segment_col:
        lines.extend(["", "--- Segmentation (most common) ---"])
        for seg, count in df[segment_col].value_counts().head(6).items():
            lines.append(f"  - {seg}: {count}")

    date_col = mapping["date"]
    if date_col:
        dates = pd.to_datetime(df[date_col], errors="coerce").dropna()
        if len(dates):
            monthly = dates.dt.to_period("M").value_counts().sort_index()
            lines.extend(["", "--- Monthly Trends (record counts) ---"])
            for period, count in monthly.tail(6).items():
                lines.append(f"  - {period}: {count}")

    dtypes = df.dtypes.astype(str).to_dict()
    numeric_cols = [c for c, t in dtypes.items() if "int" in t or "float" in t]
    if numeric_cols:
        lines.extend(["", "--- Numeric Column Highlights ---"])
        for col in numeric_cols[:5]:
            s = pd.to_numeric(df[col], errors="coerce").dropna()
            if len(s):
                lines.append(
                    f"  - {col}: mean={s.mean():.2f}, sum={s.sum():,.2f}"
                )

    if kpis["warnings"]:
        lines.extend(["", "--- Data Notes ---"])
        lines.extend(kpis["warnings"])

    return "\n".join(lines)
