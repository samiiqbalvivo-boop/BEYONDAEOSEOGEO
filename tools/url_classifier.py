#!/usr/bin/env python3
"""Classify URL paths into broad page types; review results before strategy use."""
import csv
import sys
from urllib.parse import urlparse

RULES = (
    ("Conversion", ("contact", "book", "booking", "quote", "checkout", "cart")),
    ("Service", ("service", "services", "solution", "solutions")),
    ("Product", ("product", "products", "shop", "item")),
    ("Course", ("course", "courses", "academy", "training")),
    ("Trust", ("about", "team", "leadership", "testimonial", "case-study")),
    ("Blog/Support", ("blog", "article", "guide", "help", "support", "faq")),
)

def classify(url):
    path = urlparse(url).path.lower().strip("/")
    segments = tuple(segment for segment in path.split("/") if segment)
    for label, keywords in RULES:
        if any(any(word in segment for word in keywords) for segment in segments):
            return label
    return "Unknown"

def main():
    writer = csv.writer(sys.stdout)
    writer.writerow(("url", "classification"))
    for raw in sys.stdin:
        url = raw.strip()
        if url:
            writer.writerow((url, classify(url)))

if __name__ == "__main__":
    main()
