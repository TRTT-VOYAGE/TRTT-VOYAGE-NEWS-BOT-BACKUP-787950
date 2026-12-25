import unittest

from html_safety import escape_html, safe_http_url


class HtmlSafetyTests(unittest.TestCase):
    def test_escapes_markup_and_attribute_quotes(self):
        self.assertEqual(
            escape_html('<script>alert("x")</script>'),
            '&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;',
        )

    def test_allows_absolute_http_and_https_urls(self):
        self.assertEqual(safe_http_url(" https://example.com/path?q=1 "), "https://example.com/path?q=1")
        self.assertEqual(safe_http_url("http://example.test"), "http://example.test")

    def test_rejects_non_http_schemes_and_relative_urls(self):
        for value in ("javascript:alert(1)", "data:text/html,hi", "//example.com/path", "/relative/path"):
            with self.subTest(value=value):
                self.assertIsNone(safe_http_url(value))

    def test_rejects_credentials_and_malformed_ports(self):
        for value in ("https://user:pass@example.com/", "https://example.com:99999/"):
            with self.subTest(value=value):
                self.assertIsNone(safe_http_url(value))

    def test_rejects_control_characters_in_urls(self):
        for value in ("https://example.com/a\\nb", "https://example.com/a\\tb", "https://example.com/a\\rb"):
            with self.subTest(value=value):
                self.assertIsNone(safe_http_url(value))

    def test_rejects_non_string_and_empty_values(self):
        for value in (None, 42, "", "   "):
            with self.subTest(value=value):
                self.assertIsNone(safe_http_url(value))


if __name__ == "__main__":
    unittest.main()
