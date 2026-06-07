"""Prompt templates for Gemini business consulting."""

BUSINESS_INSIGHTS_PROMPT = """You are an experienced business consultant and business intelligence expert.

Analyze the provided business data summary.

Provide the following sections with clear headings. Use professional consulting language.

1. Executive Summary
2. Key Insights
3. Major Strengths
4. Major Weaknesses
5. Risks
6. Growth Opportunities
7. Strategic Recommendations

Be specific to the numbers and patterns in the summary. Avoid generic filler.

BUSINESS DATA SUMMARY:
{summary}
"""

SWOT_PROMPT = """Generate a SWOT analysis from the business data summary below.

Respond with ONLY valid JSON (no markdown, no code fences, no extra text).
Use this exact structure:

{{
  "strengths": ["point 1", "point 2", "point 3"],
  "weaknesses": ["point 1", "point 2", "point 3"],
  "opportunities": ["point 1", "point 2", "point 3"],
  "threats": ["point 1", "point 2", "point 3"]
}}

Rules:
- 3 to 6 concise bullets per array
- Base every point on evidence from the summary
- Use plain strings only (no nested objects)

BUSINESS DATA SUMMARY:
{summary}
"""

ACTION_PLAN_PROMPT = """Create a realistic 30-Day Business Improvement Plan based on the business data summary below.

Format exactly as:

Week 1
Objectives:
- ...
Tasks:
- ...

Week 2
Objectives:
- ...
Tasks:
- ...

Week 3
Objectives:
- ...
Tasks:
- ...

Week 4
Objectives:
- ...
Tasks:
- ...

Make objectives measurable and tasks actionable for a small-to-mid-size business team.

BUSINESS DATA SUMMARY:
{summary}
"""

PROBLEM_SOLUTION_PROMPT = """You are a senior operations consultant performing root cause analysis.

Based on the business data summary, identify the top 3 business problems evident from the data.

For each problem, provide exactly this structure:

Problem:
<one clear problem statement>

Cause:
<likely root cause tied to the data>

Solution:
<specific recommended fix>

Use plain, executive-ready language.

BUSINESS DATA SUMMARY:
{summary}
"""
