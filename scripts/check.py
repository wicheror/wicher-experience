#!/usr/bin/env python3
"""Check real output: local links, fragments, assets, IDs, language and metadata."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'dist'
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids=set();self.links=[];self.errors=[];self.h1=0;self.language=None;self.description=False;self.title=False
    def handle_starttag(self,tag,attributes):
        a=dict(attributes)
        if a.get('id'):
            if a['id'] in self.ids:self.errors.append('Duplicate id: '+a['id'])
            self.ids.add(a['id'])
        if tag=='html':self.language=a.get('lang')
        if tag=='h1':self.h1+=1
        if tag=='title':self.title=True
        if tag=='meta' and a.get('name')=='description':self.description=bool(a.get('content'))
        if tag=='img' and not a.get('alt'):self.errors.append('Image missing descriptive alt')
        for key in ['href','src']:
            if key in a:self.links.append(a[key])

pages={}
errors=[]
for path in sorted(root.rglob('*.html')):
    page=Page();page.feed(path.read_text(encoding='utf-8'));pages[path.resolve()]=page
    relative=path.relative_to(root)
    expected='en' if relative.parts[0]=='en' else 'pl'
    if page.language!=expected:page.errors.append('Wrong document language')
    if page.h1!=1:page.errors.append('Expected exactly one h1')
    if not page.title or not page.description:page.errors.append('Missing SEO metadata')
    errors.extend(f'{relative}: {e}' for e in page.errors)
for path,page in pages.items():
    for href in page.links:
        url=urlsplit(href)
        if url.scheme or url.netloc:continue
        target=(root/unquote(url.path).lstrip('/')).resolve() if url.path.startswith('/') else (path.parent/unquote(url.path)).resolve() if url.path else path
        if target.is_dir():target=target/'index.html'
        if not target.is_file():errors.append(f'{path.relative_to(root)}: broken local link {href}')
        if url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            errors.append(f'{path.relative_to(root)}: missing anchor {href}')
if errors:
    print('\n'.join(errors));sys.exit(1)
print(f'PASS: {len(pages)} pages; local links, anchors, assets, unique IDs, languages, headings and metadata.')
