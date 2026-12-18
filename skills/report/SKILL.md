---
name: report
description: Turn SEO, AEO or GEO audit findings and supplied evidence into a clear, prioritized report. Use when asked to prepare, format, or summarize an audit for stakeholders.
---

# Prepare an SEO, AEO and GEO report

Create a report from audit findings, project files, or evidence supplied by the user. If no findings are supplied, inspect the current conversation and project for them. Do not imply an audit was performed when only notes were provided; identify missing evidence and scope.

## Workflow

1. Confirm the intended audience and format from context. Default to a concise Markdown report saved in the project only when the user asks for a saved report; otherwise return it in the response.
2. Preserve the audit scope, date, evidence, sample size and limitations. Separate observed facts from interpretation and recommendations.
3. Group duplicate findings and order actions by severity, impact, confidence, effort and dependency. Keep suggested fixes concrete and verifiable.
4. Include only metrics present in the evidence. Never fabricate scores, traffic, conversions, citations, coverage, or business details. If a score is requested but the evidence is inadequate, explain what is missing instead of inventing a value.
5. Link recommendations to source URLs or repository file paths when available. Include a short validation method and owner only when known.

## Output

Use these sections as relevant:

- Title, site or project, date, and audience
- Executive summary
- Scope and methodology
- Findings table: priority, issue, evidence, impact, recommended action
- Phased action plan with effort, dependencies and validation
- Limitations and data needed for a stronger assessment

Choose Markdown by default. Create HTML, PDF, or other deliverables only when requested and supported by available tools. Do not deploy, send, or publish the report unless explicitly asked.
