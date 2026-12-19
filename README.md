# Beyond SEO

**An independent, evidence-led toolkit for technical SEO, content quality, and answer visibility.**

Beyond SEO helps practitioners inspect website structure, organize findings, and turn verified evidence into practical recommendations.

> This is an independently developed project. It is not affiliated with or endorsed by any other SEO package or service.

## Current capabilities

- Parse XML sitemaps and sitemap indexes.
- Classify URLs by common page intent and site section.
- Audit saved HTML for titles, descriptions, headings, canonical tags, and indexability signals.
- Analyze internal-link CSV exports.
- Build Markdown reports from evidence-backed JSON findings.
- Follow a reusable SEO workflow in SKILL.md.

## Quick start

Requires Python 3.10 or newer. Core tools use only the Python standard library.

    python -m venv .venv
    # Windows: .venv\\Scripts\\activate
    # macOS/Linux: source .venv/bin/activate
    python -m unittest discover -s tests -v

### Audit a saved HTML page

    python -m tools.html_audit path/to/page.html

### Classify a URL

    python -m tools.url_classifier https://example.com/blog/seo-guide

### Parse a sitemap

    python -m tools.sitemap_extractor https://example.com/sitemap.xml

Only scan sites you own or are authorized to assess. Respect robots.txt, rate limits, and site terms.

### Build a report

Use examples/findings.example.json as the input format:

    python -m tools.report_builder examples/findings.example.json --output report.md

## Commercial product

The planned commercial offer is a one-time purchase. The product package, customer licence, support period, update entitlement, refund policy, and price must be finalized before launch. See docs/COMMERCIAL_PLAN.md and EULA.md.

This repository is currently public. A proprietary notice does not make public source code private. Do not place trade secrets or paid distribution packages here until repository visibility and distribution are intentionally configured.

## Evidence standard

Every recommendation should identify the observed issue, supporting evidence, likely impact, practical next action, and priority. Do not present guesses as crawl findings. Mark missing data as not assessed.

## Limitations

This toolkit is not a replacement for a full crawler, Search Console, analytics, log analysis, backlink index, or human review. It does not promise rankings, traffic, citations, or conversion growth.

## Contributing

See CONTRIBUTING.md. Do not contribute confidential data or third-party material without permission.

## Security

See SECURITY.md. Never commit API keys, credentials, customer exports, or private crawl data.

## Licence

The project is marked proprietary, all rights reserved. See LICENSE and EULA.md. Access to this public repository is not a commercial licence.
