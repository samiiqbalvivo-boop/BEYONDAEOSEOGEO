#!/usr/bin/env python3
"""Report availability of optional Beyond SEO integrations without exposing secrets."""
import importlib.util
import json
import os
import sys

ENV_KEYS = (
    "APIFY_API_TOKEN",
    "PAGESPEED_API_KEY",
    "GSC_EXPORT_PATH",
    "GA4_EXPORT_PATH",
    "AHREFS_EXPORT_PATH",
    "SEMRUSH_EXPORT_PATH",
    "MOZ_EXPORT_PATH",
)
OPTIONAL_PACKAGES = ("requests", "apify")

result = {
    "python_version": sys.version.split()[0],
    "integrations": {key: bool(os.getenv(key)) for key in ENV_KEYS},
    "optional_packages": {
        package: importlib.util.find_spec(package) is not None
        for package in OPTIONAL_PACKAGES
    },
    "secrets_printed": False,
}
print(json.dumps(result, indent=2))
