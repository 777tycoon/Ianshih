from pathlib import Path
from html.parser import HTMLParser
import argparse
import json
import xml.etree.ElementTree as ET
from urllib.parse import urljoin

class Article(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.code_depth = 0
        self.text = []
        self.anchors = []
        self.code_link_errors = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'section' and 'article-content' in attrs.get('class', '').split():
            self.depth = 1
        elif self.depth and tag == 'section':
            self.depth += 1
        if not self.depth:
            return
        if tag == 'code':
            self.code_depth += 1
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6') and attrs.get('id'):
            self.anchors.append(attrs['id'])
        if self.code_depth and tag == 'a' and 'internal-link' in attrs.get('class', '').split():
            self.code_link_errors += 1

    def handle_endtag(self, tag):
        if self.depth and tag == 'code':
            self.code_depth = max(0, self.code_depth - 1)
        if self.depth and tag == 'section':
            self.depth -= 1

    def handle_data(self, data):
        if self.depth:
            self.text.append(data)

def inspect(path):
    parsed = Article()
    parsed.feed(path.read_text(encoding='utf-8'))
    return parsed

def main():
    parser = argparse.ArgumentParser(description='Compare a preserved v3 build with the v4 candidate.')
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--candidate', type=Path, required=True)
    args = parser.parse_args()
    before, after = args.baseline.resolve(), args.candidate.resolve()
    if before == after:
        parser.error('Baseline and candidate must be separate directories.')
    old_paths = {str(p.relative_to(before)) for p in before.rglob('*.html')}
    new_paths = {str(p.relative_to(after)) for p in after.rglob('*.html')}
    text_changes, anchor_changes, code_errors = [], [], []
    articles = list((before / 'p').glob('*/index.html'))
    for p in articles:
        rel = p.relative_to(before)
        if not (after / rel).exists():
            continue
        old, new = inspect(p), inspect(after / rel)
        if ''.join(''.join(old.text).split()) != ''.join(''.join(new.text).split()):
            text_changes.append(str(rel))
        if old.anchors != new.anchors:
            anchor_changes.append(str(rel))
        if new.code_link_errors:
            code_errors.append(str(rel))
    old_search = json.loads((before / 'search/index.json').read_text(encoding='utf-8'))
    new_search = json.loads((after / 'search/index.json').read_text(encoding='utf-8'))
    old_rss = ET.parse(before / 'index.xml').getroot()
    new_rss = ET.parse(after / 'index.xml').getroot()
    old_links = [e.findtext('link') for e in old_rss.findall('./channel/item')]
    new_links = [e.findtext('link') for e in new_rss.findall('./channel/item')]
    report = {
        'html_paths_before': len(old_paths), 'html_paths_after': len(new_paths),
        'changed_paths': sorted(old_paths ^ new_paths), 'articles_compared': len(articles),
        'article_text_changes': text_changes, 'heading_anchor_changes': anchor_changes,
        'wikilink_inside_code_errors': code_errors,
        'search_records_before': len(old_search), 'search_records_after': len(new_search),
        'search_urls_preserved': sorted(urljoin(old_rss.findtext('./channel/link'), p['permalink']) for p in old_search) == sorted(urljoin(new_rss.findtext('./channel/link'), p['permalink']) for p in new_search),
        'rss_items_before': len(old_links), 'rss_items_after': len(new_links),
        'rss_item_urls_preserved': old_links == new_links,
        'llms_present': (after / 'llms.txt').exists(),
        'robots_present_before': (before / 'robots.txt').exists(),
        'robots_present_after': (after / 'robots.txt').exists(),
    }
    passed = (old_paths == new_paths and not text_changes and not anchor_changes and not code_errors
              and len(old_search) == len(new_search) and report['search_urls_preserved']
              and old_links == new_links and report['llms_present']
              and report['robots_present_before'] == report['robots_present_after'])
    report['passed'] = passed
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if passed else 1

if __name__ == '__main__':
    raise SystemExit(main())
