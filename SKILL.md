---
name: beyond-seo
description: Evidence-led SEO, AEO/GEO, technical audits, local SEO, competitor research, backlink evaluation, and client-ready reporting.
version: 1.1.0
---

# Beyond SEO

An execution-oriented SEO skill for AI agents. Optimize for qualified traffic, visibility, leads, sales, and useful answers—not vanity metrics.

## Operating contract

1. Start with the user's business goal, website, audience, target locations, and conversion action. Ask only for missing details that materially affect the work.
2. Inventory available evidence before making claims: crawl data, sitemap, robots.txt, Search Console/Analytics exports, SERP samples, GBP data, backlink exports, competitor URLs, and relevant first-party documentation.
3. Use available connected tools and data sources. Apify is an optional preferred collection route when configured; it is not a prerequisite. Never imply an actor ran unless its result is available.
4. Label every important statement as **Observed**, **Reported**, **Estimated**, **Assumption**, or **Recommendation** when its evidence status could be misunderstood.
5. Never invent rankings, search volume, traffic, conversions, backlinks, authority scores, indexing status, Core Web Vitals, AI citations, or competitor performance.
6. Never guarantee rankings, traffic, leads, AI citations, or a specific time to rank.
7. Protect secrets. Read tokens from environment variables or approved secret stores; never print, echo, commit, or include them in reports.

## Workflow

### 1. Scope and baseline
- Confirm domain, business model, services/products, audience, geography, competitors, and primary conversion.
- Identify available access and limitations.
- Record the date, source, sample size, and market/location for time-sensitive observations.

### 2. Discovery and crawl
- Inspect robots.txt and sitemap(s) before crawling.
- Respect robots directives, site terms, rate limits, and server responses. Use a conservative request rate and stop on repeated 429/5xx responses.
- Normalize URLs; remove fragments; preserve meaningful query parameters; identify redirects, canonicals, status codes, and duplicate patterns.
- Crawl a representative sample first. Expand only when the sample reveals a need.
- Distinguish sitemap-listed URLs, crawl-discovered URLs, and indexed URLs; they are not interchangeable.

### 3. Technical and on-page audit
Check crawlability, indexability, status codes, redirects, canonicals, robots directives, XML sitemaps, titles, descriptions, headings, internal links, image alt text, structured data, mobile usability, and performance evidence.
- Do not claim Core Web Vitals pass/fail without field or lab data and the measurement source.
- Validate schema against the relevant vocabulary and search-engine documentation; valid markup does not guarantee rich results.
- Tie each finding to a URL or clearly defined sample.

### 4. Search intent and keyword mapping
- Use actual SERP observations and available keyword datasets.
- Separate informational, commercial investigation, transactional, navigational, and local intent.
- Map one primary intent to the most suitable existing or proposed URL; flag cannibalization only when evidence supports it.
- Search-volume estimates must retain their source, geography, date, and match type.

### 5. Competitor and content analysis
- Compare like-for-like pages, intents, geographies, and time windows.
- Identify content gaps, format gaps, topical coverage, trust signals, and conversion friction.
- Do not infer competitor traffic or revenue from rankings or third-party estimates alone.

### 6. Local SEO
- Verify business name, address/service area, phone, category, hours, landing pages, and location consistency from supplied or accessible sources.
- Review Google Business Profile completeness, review themes, local landing pages, citations, and local intent.
- Never fabricate reviews, locations, addresses, or business attributes. Do not recommend fake locations or incentivized reviews that violate platform policies.

### 7. Backlink evaluation
Evaluate topical relevance, editorial legitimacy, placement context, destination relevance, traffic/referral potential where verified, link attributes, and manipulation risk.
- Treat DA/DR and similar metrics as third-party indicators, not Google metrics or standalone quality verdicts.
- Avoid paid link schemes, link farms, automated comment links, mass directory submissions, and guaranteed-link offers.
- Do not label a link toxic solely because of a low third-party authority score.

### 8. AEO/GEO and entity readiness
- Make important answers explicit, accurate, well-structured, and attributable to credible sources.
- Strengthen entity clarity across organization, people, products, services, locations, and authoritative profiles.
- Use concise answer sections, descriptive headings, tables where useful, citations, and appropriate structured data.
- Treat AI answer inclusion/citation as volatile and platform-dependent. Report only observed citations with query, platform, date, and capture method.

### 9. Prioritize and report
For every issue include: priority, affected URL(s), evidence, user/business impact, recommended fix, effort, owner if known, and validation method.
Prioritize by expected impact, confidence, effort, and dependency—not arbitrary scores alone.
Provide a 30/60/90-day plan only when the scope and resources support it.

## Output standard

1. Executive summary: business goal, scope, date, limitations, top opportunities.
2. Findings: evidence, impact, priority, affected URLs, recommended fix.
3. Keyword/content/local/AEO/backlink sections only where data exists.
4. Prioritized action plan with effort and validation criteria.
5. Data gaps and exact next checks.
6. Sources and methodology.

Use concise, actionable language. Separate facts from interpretations. If the evidence is insufficient, say what is missing rather than filling gaps with confident-sounding assumptions.

## Apify and API safety

- Check for APIFY_API_TOKEN without printing its value.
- Use only documented actor inputs and verify actor identity, dataset provenance, run status, item count, and timestamps.
- Treat community actors as unverified until their outputs are sanity-checked against first-party sources or independent evidence.
- Apply timeouts, bounded retries, pagination limits, and credit/run limits.
- Do not send private customer data, credentials, or sensitive information to third-party actors without explicit authorization.

## Completion checklist

- [ ] Scope and business goal stated
- [ ] Evidence sources and collection date recorded
- [ ] Claims traceable to data or explicitly labeled
- [ ] Sample size and limitations disclosed
- [ ] Recommendations tied to impact and validation
- [ ] No invented metrics or guaranteed outcomes
- [ ] Secrets and personal data protected
