import unittest,xml.etree.ElementTree as E
from ptbr_validate import valid,read
class ValidateTest(unittest.TestCase):
    def test_reordered_positionals(self):
        self.assertTrue(valid(E.fromstring('<string name="x">%1$s %2$d</string>'),E.fromstring('<string name="x">%2$d %1$s</string>')))
    def test_lost_argument(self):
        self.assertFalse(valid(E.fromstring('<string name="x">%1$s %2$d</string>'),E.fromstring('<string name="x">%1$s</string>')))
    def test_named_token(self):
        self.assertFalse(valid(E.fromstring('<string name="x">Press {key}</string>'),E.fromstring('<string name="x">Pressione</string>')))
    def test_named_token_preserved(self):
        self.assertTrue(valid(E.fromstring('<string name="x">Press {key}</string>'),E.fromstring('<string name="x">Pressione {key}</string>')))
    def test_url(self):
        self.assertFalse(valid(E.fromstring('<string name="x">https://example.com</string>'),E.fromstring('<string name="x">https://exemplo.com</string>')))
    def test_url_punctuation(self):
        self.assertTrue(valid(E.fromstring('<string name="x">https://example.com</string>'),E.fromstring('<string name="x">https://example.com.</string>')))
    def test_escaped_newline(self):
        self.assertFalse(valid(E.fromstring(r'<string name="x">A\nB</string>'),E.fromstring('<string name="x">A B</string>')))
    def test_plural_missing(self):
        self.assertFalse(valid(E.fromstring('<plurals name="x"><item quantity="one">%1$d</item><item quantity="other">%1$d</item></plurals>'),E.fromstring('<plurals name="x"><item quantity="one">%1$d</item></plurals>')))
    def test_plain_percent(self):
        self.assertTrue(valid(E.fromstring('<string name="x">100% only</string>'),E.fromstring('<string name="x">100% apenas</string>')))
    def test_resource_set(self):
        en=read('values');br=read('values-pt-rBR')
        self.assertEqual(set(en),set(br))
        self.assertFalse([k for k in en if not valid(en[k][1],br[k][1])])
if __name__=='__main__':unittest.main()
