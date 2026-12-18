# Beyond SEO

An independently developed, evidence-led toolkit for technical SEO, content quality, local search, and answer visibility. This project is not affiliated with or a redistribution of another SEO product.

## Features
- Parse XML sitemaps and sitemap indexes.
- Classify URL paths using transparent heuristics.
- Inspect saved HTML for title, description, canonical, robots, and H1 signals.
- Summarize internal-link CSV exports.
- Generate Markdown reports from evidence-backed JSON findings.
- Provide an AI-agent workflow in SKILL.md.

## Quick start
Python 3.10+; core tools use only the standard library.

```bash
python -m unittest discover -s tests -v
python -m tools.url_classifier https://example.com/blog/seo-guide
python -m tools.html_audit page.html
python -m tools.sitemap_extractor https://example.com/sitemap.xml
python -m tools.report_builder examples/findings.example.json --output report.md
```

Only scan websites you own or are authorized to assess. Respect robots.txt, rate limits, and terms. The sitemap utility makes a network request; the HTML audit operates only on a local file.

## Evidence standard
Every recommendation should state the observed issue, evidence, likely impact, confidence, priority, and a practical next step. Mark missing data as not assessed. Never invent rankings, traffic, backlinks, citations, or conversions.

## Limitations
This is a small audit assistant, not a full crawler or replacement for Search Console, analytics, log analysis, backlink indexes, or human review. It does not guarantee rankings, traffic, rich results, or AI citations.

See CONTRIBUTING.md and SECURITY.md. Original repository content is licensed under MIT; third-party data and dependencies retain their own terms.
