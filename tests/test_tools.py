import unittest
from tools.url_classifier import classify_url
from tools.sitemap_extractor import parse_sitemap
from tools.html_audit import audit_html
from tools.internal_links import analyze_links
from tools.report_builder import build_report

class Tests(unittest.TestCase):
    def test_article_classification(self):
        self.assertEqual(classify_url('https://example.com/blog/a')['type'], 'article')
    def test_homepage_classification(self):
        self.assertEqual(classify_url('https://example.com')['type'], 'homepage')
    def test_sitemap_urlset(self):
        xml=b'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://example.com/a</loc></url></urlset>'
        self.assertEqual(parse_sitemap(xml)['urls'], ['https://example.com/a'])
    def test_sitemap_index(self):
        xml=b'<sitemapindex><sitemap><loc>https://example.com/a.xml</loc></sitemap></sitemapindex>'
        self.assertEqual(parse_sitemap(xml)['type'], 'sitemap_index')
    def test_html_missing_metadata(self):
        result=audit_html('<html><body>Text</body></html>')
        self.assertEqual({x['check'] for x in result['findings']}, {'title','meta_description','h1'})
    def test_html_valid_metadata(self):
        result=audit_html('<title>T</title><meta name="description" content="D"><h1>H</h1>')
        self.assertEqual(result['findings'], [])
    def test_internal_only(self):
        rows=[{'source_url':'https://a.com/1','target_url':'https://a.com/2'},{'source_url':'https://a.com/1','target_url':'https://b.com/3'}]
        self.assertEqual(analyze_links(rows)['internal_link_rows'], 1)
    def test_report_evidence(self):
        self.assertIn('No title found', build_report({'findings':[{'issue':'Missing title','evidence':'No title found'}]}))

if __name__ == '__main__': unittest.main()
