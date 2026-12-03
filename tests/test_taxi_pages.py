import unittest
import json
import re
import shutil
import tempfile
from pathlib import Path
from urllib.parse import urlparse, parse_qs, unquote
from lxml import html
from scripts.taxi_pages import build_taxi_pages, render_section

ROOT = Path(__file__).resolve().parents[1]
LANGS = ('sq', 'en', 'de')
SLUGS = ('privacy', 'delete-account', 'support', 'terms')

def route(slug, lang):
    return f'/taxi/{slug}/' + (f'{lang}/' if lang != 'sq' else '')

class TaxiPagesTests(unittest.TestCase):
    def doc(self, slug, lang):
        return html.fromstring((ROOT / route(slug, lang).lstrip('/') / 'index.html').read_text(encoding='utf-8'))

    def test_static_localized_routes_and_assets(self):
        for slug in SLUGS:
            for lang in LANGS:
                with self.subTest(slug=slug, lang=lang):
                    doc = self.doc(slug, lang)
                    self.assertEqual(doc.get('lang'), lang)
                    self.assertEqual(len(doc.xpath('//h1')), 1)
                    self.assertEqual(doc.xpath('//link[@rel="canonical"]/@href'), ['https://prej-tech.com' + route(slug, lang)])
                    alternates = dict(zip(doc.xpath('//link[@hreflang]/@hreflang'), doc.xpath('//link[@hreflang]/@href')))
                    self.assertEqual(alternates, {**{l: 'https://prej-tech.com' + route(slug, l) for l in LANGS}, 'x-default': 'https://prej-tech.com' + route(slug, 'sq')})
                    self.assertTrue(doc.xpath('//main[@id="main"]'))
                    self.assertIn('PREJ SH.P.K.', doc.text_content())
                    self.assertIn('PREJ Taxi Rider', doc.text_content())
                    self.assertIn('PREJ Taxi Driver', doc.text_content())
                    self.assertFalse(doc.xpath('//*[@data-status="draft"]|//meta[@name="robots" and contains(@content,"noindex")]'))
                    self.assertFalse(doc.xpath('//form|//script|//iframe'))
                    for link in doc.xpath('//@href|//@src'):
                        if link.startswith('/'):
                            self.assertTrue((ROOT / link.lstrip('/').split('#')[0]).exists(), link)
                        elif link.startswith('#'):
                            self.assertTrue(doc.xpath('//*[@id=$id]', id=link[1:]))

    def test_deletion_email_draft_and_manual_fallback(self):
        for lang in LANGS:
            doc = self.doc('delete-account', lang)
            link = doc.xpath('//a[@id="request-email"]/@href')[0]
            parsed = urlparse(link)
            self.assertEqual(parsed.scheme, 'mailto')
            self.assertEqual(parsed.path, 'ferizixhevdet@gmail.com')
            query = parse_qs(parsed.query)
            self.assertIn('PREJ', query['subject'][0])
            self.assertIn('PREJ Taxi Rider', query['body'][0])
            self.assertIn('PREJ Taxi Driver', query['body'][0])
            self.assertNotIn('cc', query)
            self.assertNotIn('bcc', query)
            self.assertTrue(doc.xpath('//*[@id="manual-email"]'))
            self.assertIn('ferizixhevdet@gmail.com', doc.xpath('//*[@id="manual-email"]')[0].text_content())
            self.assertTrue(doc.xpath('//*[@id="send-explanation"]'))
            self.assertTrue(doc.xpath('//*[@id="request-scope"]'))
            self.assertTrue(doc.xpath('//*[@id="sensitive-warning"]'))
            self.assertFalse(doc.xpath('//*[@role="alert" or @role="status"]'))

    def test_privacy_identity_providers_rights_and_retention_are_explicit(self):
        for lang in LANGS:
            doc = self.doc('privacy', lang)
            for name in ('com.prejtaxi.rider', 'com.prejtaxi.driver', 'Twilio', 'Expo', 'Firebase', 'Google', 'ngrok', 'GitHub'):
                self.assertIn(name, doc.text_content())
            for section in ('controller', 'location', 'data', 'purposes', 'sharing', 'transfers', 'retention', 'request-deadline', 'rights'):
                self.assertTrue(doc.xpath('//*[@id=$id]', id=section))
            self.assertIn('https://aip.rks-gov.net/', doc.xpath('//a/@href'))
            for link in doc.xpath('//section//a/@href'):
                self.assertEqual(urlparse(link).scheme, 'https')
            deletion = self.doc('delete-account', lang)
            self.assertTrue(deletion.xpath('//*[@id="in-app"]'))
            terms = self.doc('terms', lang)
            for section in ('service', 'account', 'payments', 'safety', 'availability', 'demo', 'rights'):
                self.assertTrue(terms.xpath('//*[@id=$id]', id=section))

    def test_clean_generation_produces_twelve_pages_and_escapes_text(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(ROOT / 'i18n', root / 'i18n', ignore=shutil.ignore_patterns('template.html'))
            source = root / 'i18n/taxi-en.json'
            data = json.loads(source.read_text(encoding='utf-8'))
            data['terms']['sections'][0]['paragraphs'].append('<script>alert("unsafe")</script> & text')
            source.write_text(json.dumps(data), encoding='utf-8')
            build_taxi_pages(root)
            self.assertEqual(len(list((root / 'taxi').rglob('index.html'))), 12)
            generated = root / 'taxi/terms/en/index.html'
            document = html.fromstring(generated.read_text(encoding='utf-8'))
            self.assertFalse(document.xpath('//script'))
            self.assertIn('<script>alert("unsafe")</script> & text', document.text_content())
            first = {p.relative_to(root): p.read_bytes() for p in (root / 'taxi').rglob('index.html')}
            build_taxi_pages(root)
            self.assertEqual(first, {p.relative_to(root): p.read_bytes() for p in (root / 'taxi').rglob('index.html')})

    def test_public_files_have_no_credentials_or_development_placeholders(self):
        patterns = (r'AIza[0-9A-Za-z_-]{30,}', r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
                    r'\b(?:sk_live_|ghp_|github_pat_)[A-Za-z0-9_]{15,}', r'Bearer\s+eyJ',
                    r'localhost|127\.0\.0\.1|data-status="draft"|ROUTING_PROVIDER|DATABASE_URL')
        for path in [*(ROOT / 'i18n').glob('taxi-*.json'), *(ROOT / 'taxi').rglob('index.html')]:
            text = path.read_text(encoding='utf-8')
            for pattern in patterns:
                self.assertIsNone(re.search(pattern, text), f'{path.name}: {pattern}')

    def test_reference_links_reject_executable_or_credential_urls(self):
        for url in ('javascript:alert(1)', 'http://example.com/', 'https://user:secret@example.com/', '//example.com/'):
            with self.subTest(url=url), self.assertRaises(ValueError):
                render_section({'id': 'references', 'title': 'References', 'paragraphs': [],
                                'links': [{'label': 'Source', 'url': url}]})

if __name__ == '__main__':
    unittest.main()
