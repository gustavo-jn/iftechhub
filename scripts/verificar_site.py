"""Verifica estrutura HTML, links locais e acesso aos PDFs sem dependências externas."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parent.parent
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.ids, self.links, self.stack, self.errors = path, [], [], [], []
        self.headings = 0
        self.feed(path.read_text(encoding='utf-8'))
        self.close()
        if self.stack:
            self.errors.append(f'Tags sem fechamento: {self.stack}')
        for identifier, count in Counter(self.ids).items():
            if count > 1:
                self.errors.append(f'ID repetido: {identifier}')

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        for attribute in ('href', 'src'):
            if attrs.get(attribute):
                self.links.append(attrs[attribute])
        if tag == 'h1':
            self.headings += 1
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f'Linha {self.getpos()[0]}: fechamento inesperado de {tag}; contexto {self.stack[-3:]}')
        else:
            self.stack.pop()


pages = {p.resolve(): Page(p) for p in [*ROOT.glob('*.html'), *ROOT.glob('demandantes/*.html')]}
errors, local_links, linked_pdfs = [], 0, set()
for path, page in pages.items():
    errors.extend(f'{path.name}: {error}' for error in page.errors)
    if path.parent == ROOT and page.headings != 1:
        errors.append(f'{path.name}: esperado um h1, encontrados {page.headings}')
    for link in page.links:
        parts = urlsplit(link)
        if parts.scheme or parts.netloc:
            continue
        target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
        local_links += 1
        if not target.is_file():
            errors.append(f'{path.name}: arquivo inexistente: {link}')
        elif parts.fragment and target in pages and unquote(parts.fragment) not in pages[target].ids:
            errors.append(f'{path.name}: âncora inexistente: {link}')
        if target.suffix.lower() == '.pdf':
            linked_pdfs.add(target)

for pdf in (ROOT / 'documentos').glob('*.pdf'):
    if pdf.resolve() not in linked_pdfs:
        errors.append(f'Documento sem link: {pdf.name}')
if (ROOT / 'area-participante.html').exists():
    errors.append('A Área do Participante ainda existe.')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
print(f'OK: {len(pages)} páginas, {local_links} links locais e {len(linked_pdfs)} PDFs verificados.')
