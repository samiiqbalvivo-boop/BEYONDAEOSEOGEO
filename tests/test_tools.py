import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_tool(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class ToolTests(unittest.TestCase):
    def test_url_classifier_uses_path_not_domain(self):
        module = load_tool("url_classifier")
        self.assertEqual(module.classify("https://blog.example.com/about-us"), "Trust")
        self.assertEqual(module.classify("https://example.com/blog/how-to"), "Blog/Support")
        self.assertEqual(module.classify("https://example.com/contact"), "Conversion")
        self.assertEqual(module.classify("https://example.com/"), "Unknown")

    def test_report_builder_flags_missing_evidence(self):
        module = load_tool("report_builder")
        report = module.build({"findings": [{"issue": "Missing title"}]}, "Test")
        self.assertIn("Incomplete:", report)
        self.assertIn("Needs evidence", report)

    def test_report_builder_escapes_table_delimiters(self):
        module = load_tool("report_builder")
        data = {"findings": [{
            "issue": "Title | missing", "evidence": "URL /a",
            "impact": "Low", "recommendation": "Add title", "priority": "P2"
        }]}
        report = module.build(data, "Test")
        self.assertIn("Title \\| missing", report)

if __name__ == "__main__":
    unittest.main()
