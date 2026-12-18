# Beyond SEO

An execution-oriented SEO skill for AI agents. It covers technical SEO, on-page optimization, keyword and competitor research, local SEO, backlink evaluation, AEO/GEO, and evidence-based reporting.

## What's included

- `SKILL.md`: operating contract, end-to-end workflow, data-quality rules, and output standards.
- `tools/`: lightweight Python helpers for environment checks, sitemap extraction, URL classification, and Markdown report generation.
- `tests/`: regression tests for key helper behavior.
- `requirements.txt`: optional runtime dependencies.

## Design principles

- No fabricated rankings, traffic, search volumes, backlinks, authority scores, or AI citations.
- No guaranteed ranking or traffic claims.
- Every important finding should include evidence, impact, a recommended fix, and a validation method.
- Third-party authority metrics are directional indicators, not standalone quality judgments.
- Respect robots directives, site terms, rate limits, and platform policies.
- Never print or commit API tokens.

## Quick start

Use the skill instructions in `SKILL.md`. Python helpers require Python 3.9+.

```bash
python -m pip install -r requirements.txt
python tools/check_environment.py
python tools/sitemap_extractor.py https://example.com/sitemap.xml
printf '%s\n' 'https://example.com/blog/post' 'https://example.com/contact' | python tools/url_classifier.py
python -m unittest discover -s tests -v
```

The sitemap tool reads XML sitemap indexes and URL sets, applies bounded limits, and reports HTTP/XML errors. The URL classifier is heuristic; manually review its output before using it for decisions.

## Data and limitations

Tools do not independently establish search rankings, organic traffic, conversions, index coverage, Core Web Vitals, backlink quality, or AI-answer visibility. Those require appropriate source data. Record the source, date, geography, sample size, and limitations for each measurement.

## License

No license has been added. All rights remain with the repository owner until a license is chosen.
