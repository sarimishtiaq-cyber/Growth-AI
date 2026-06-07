"""Google Gemini integration for business intelligence."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from dotenv import load_dotenv

from utils.prompts import (
    ACTION_PLAN_PROMPT,
    BUSINESS_INSIGHTS_PROMPT,
    PROBLEM_SOLUTION_PROMPT,
    SWOT_PROMPT,
)

_ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(_ENV_PATH, override=True)

DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"


def _get_api_key() -> Optional[str]:
    key = (os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY") or "").strip()
    return key or None


def _configure_client():
    api_key = _get_api_key()
    if not api_key:
        raise ValueError(
            "Missing API key. Set GOOGLE_API_KEY or GEMINI_API_KEY in your .env file."
        )
    try:
        import google.generativeai as genai
    except ImportError as exc:
        raise ImportError(
            "google-generativeai is not installed. Run: pip install google-generativeai"
        ) from exc

    genai.configure(api_key=api_key)
    return genai.GenerativeModel(DEFAULT_MODEL)


def _generate(prompt: str) -> Tuple[str, Optional[str]]:
    """Returns (text, error_message)."""
    load_dotenv(_ENV_PATH, override=True)
    try:
        model = _configure_client()
        response = model.generate_content(prompt)
        text = getattr(response, "text", None) or ""
        if not text.strip():
            return "", "Gemini returned an empty response. Try again."
        return text.strip(), None
    except ValueError as exc:
        return "", str(exc)
    except Exception as exc:
        err = str(exc)
        if "quota" in err.lower() or "429" in err:
            return "", (
                "Gemini quota exceeded. Wait a minute and retry, or set "
                "GEMINI_MODEL=gemini-2.5-flash in .env."
            )
        if "api key" in err.lower() or "api_key" in err.lower():
            return "", "Invalid Gemini API key. Check GOOGLE_API_KEY in .env."
        return "", f"Gemini API error: {err[:500]}"


def generate_business_insights(summary: str) -> Tuple[str, Optional[str]]:
    prompt = BUSINESS_INSIGHTS_PROMPT.format(summary=summary)
    return _generate(prompt)


def generate_swot(summary: str) -> Tuple[str, Optional[str]]:
    prompt = SWOT_PROMPT.format(summary=summary)
    return _generate(prompt)


def generate_action_plan(summary: str) -> Tuple[str, Optional[str]]:
    prompt = ACTION_PLAN_PROMPT.format(summary=summary)
    return _generate(prompt)


def generate_problem_solution_analysis(summary: str) -> Tuple[str, Optional[str]]:
    prompt = PROBLEM_SOLUTION_PROMPT.format(summary=summary)
    return _generate(prompt)


def parse_insights_sections(text: str) -> dict:
    """Split AI insights into expandable sections by numbered headings."""
    sections = {}
    current_key = "Overview"
    current_lines = []

    for line in text.splitlines():
        stripped = line.strip()
        if stripped and stripped[0].isdigit() and "." in stripped[:4]:
            if current_lines:
                sections[current_key] = "\n".join(current_lines).strip()
            current_key = stripped.split(".", 1)[-1].strip()
            current_lines = []
        else:
            current_lines.append(line)

    if current_lines:
        sections[current_key] = "\n".join(current_lines).strip()

    if len(sections) <= 1 and text:
        sections = {"Full Analysis": text}
    return sections


SWOT_KEYS = ["Strengths", "Weaknesses", "Opportunities", "Threats"]
JSON_KEY_MAP = {
    "strengths": "Strengths",
    "weaknesses": "Weaknesses",
    "opportunities": "Opportunities",
    "threats": "Threats",
}


def _strip_code_fence(text: str) -> str:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```\s*$", "", cleaned)
    return cleaned.strip()


def _bullets_from_value(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        lines = [f"- {str(item).strip()}" for item in value if str(item).strip()]
        return "\n".join(lines)
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return ""
        if "\n" in text or text.startswith("-"):
            return text
        return f"- {text}"
    return f"- {str(value).strip()}"


def _parse_swot_json(text: str) -> Dict[str, str]:
    result = {k: "" for k in SWOT_KEYS}
    cleaned = _strip_code_fence(text)
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r"\{[\s\S]*\}", cleaned)
        if not match:
            return result
        try:
            data = json.loads(match.group(0))
        except json.JSONDecodeError:
            return result

    if isinstance(data, dict) and len(data) == 1:
        inner = next(iter(data.values()))
        if isinstance(inner, dict):
            data = inner

    if not isinstance(data, dict):
        return result

    for json_key, card_key in JSON_KEY_MAP.items():
        for dk, dv in data.items():
            if str(dk).lower().replace(" ", "_") == json_key:
                result[card_key] = _bullets_from_value(dv)
                break
    return result


def _normalize_swot_heading(line: str) -> str:
    s = line.strip()
    s = re.sub(r"^#+\s*", "", s)
    s = re.sub(r"^\d+[\.\)]\s*", "", s)
    s = re.sub(r"^[-*]\s+", "", s)
    s = re.sub(r"\*+", "", s)
    return s.strip().rstrip(":").strip().lower()


def _is_swot_header(line: str, key: str) -> bool:
    norm = _normalize_swot_heading(line)
    kl = key.lower()
    if norm == kl:
        return True
    if norm.startswith(kl + ":"):
        return True
    return bool(re.match(rf"^{re.escape(kl)}$", norm))


def _parse_swot_markdown(text: str) -> Dict[str, str]:
    result = {k: "" for k in SWOT_KEYS}
    cleaned = _strip_code_fence(text)

    for i, key in enumerate(SWOT_KEYS):
        others = SWOT_KEYS[i + 1 :]
        if others:
            stop = "|".join(re.escape(k) for k in others)
            pattern = rf"(?is)\b{re.escape(key)}\b\s*:?\s*(.*?)(?=\b(?:{stop})\b\s*:?|\Z)"
        else:
            pattern = rf"(?is)\b{re.escape(key)}\b\s*:?\s*(.*)\Z"
        match = re.search(pattern, cleaned)
        if match:
            body = match.group(1).strip()
            body = re.sub(r"^[\s\-:]+", "", body)
            if body:
                result[key] = body

    if any(result.values()):
        return result

    lines_map: Dict[str, List[str]] = {k: [] for k in SWOT_KEYS}
    current: Optional[str] = None
    for line in cleaned.splitlines():
        if not line.strip():
            continue
        header = next((k for k in SWOT_KEYS if _is_swot_header(line, k)), None)
        if header:
            current = header
            inline = re.split(r":", line, maxsplit=1)
            if len(inline) > 1 and inline[1].strip():
                lines_map[current].append(inline[1].strip())
            continue
        if current:
            lines_map[current].append(line)

    for key in SWOT_KEYS:
        result[key] = "\n".join(lines_map[key]).strip()
    return result


def parse_swot_cards(text: str) -> dict:
    """Parse SWOT from JSON (preferred) or markdown text."""
    if not text or not str(text).strip():
        return {k: "" for k in SWOT_KEYS}

    cards = _parse_swot_json(text)
    if swot_cards_have_content(cards):
        return cards
    return _parse_swot_markdown(text)


def swot_cards_have_content(cards: dict) -> bool:
    for value in cards.values():
        t = (value or "").strip()
        if t and t.lower() != "_no content generated._":
            return True
    return False


def format_swot_for_display(cards: dict) -> str:
    parts = []
    for key in SWOT_KEYS:
        body = cards.get(key, "").strip()
        if body:
            parts.append(f"**{key}**\n{body}")
    return "\n\n".join(parts)
