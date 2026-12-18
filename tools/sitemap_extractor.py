#!/usr/bin/env python3
"""Extract URLs from XML sitemaps and sitemap indexes safely."""
import argparse
import sys
import time
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

try:
    import requests
except ImportError:
    requests = None

MAX_SITEMAPS = 100
MAX_URLS = 100000
USER_AGENT = "BeyondSEO-SitemapInspector/1.1 (+https://github.com/)"

def valid_http_url(value):
    parsed = urlparse(value)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)

def fetch_xml(url, timeout, session):
    response = session.get(url, timeout=timeout, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    if len(response.content) > 20 * 1024 * 1024:
        raise ValueError("Sitemap exceeds the 20 MiB safety limit")
    return ET.fromstring(response.content)

def extract(url, timeout=20, delay=0.2):
    if requests is None:
        raise RuntimeError("Missing dependency: install requests")
    session = requests.Session()
    pending, seen_sitemaps, urls = [url], set(), []
    while pending:
        current = pending.pop(0)
        if current in seen_sitemaps:
            continue
        if len(seen_sitemaps) >= MAX_SITEMAPS:
            raise RuntimeError(f"Stopped at sitemap limit ({MAX_SITEMAPS})")
        if not valid_http_url(current):
            raise ValueError(f"Invalid sitemap URL: {current}")
        seen_sitemaps.add(current)
        root = fetch_xml(current, timeout, session)
        kind = root.tag.rsplit("}", 1)[-1].lower()
        locations = [
            (node.text or "").strip()
            for node in root.iter()
            if node.tag.rsplit("}", 1)[-1].lower() == "loc"
        ]
        if kind == "sitemapindex":
            pending.extend(loc for loc in locations if valid_http_url(loc))
        elif kind == "urlset":
            urls.extend(loc for loc in locations if valid_http_url(loc))
        else:
            raise ValueError(f"Unsupported XML root element: {kind or 'unknown'}")
        if len(urls) > MAX_URLS:
            raise RuntimeError(f"Stopped at URL limit ({MAX_URLS})")
        if pending and delay:
            time.sleep(delay)
    return urls

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="Absolute URL of sitemap.xml or sitemap index")
    parser.add_argument("--timeout", type=int, default=20)
    parser.add_argument("--delay", type=float, default=0.2)
    args = parser.parse_args()
    try:
        for item in extract(args.url, args.timeout, args.delay):
            print(item)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
