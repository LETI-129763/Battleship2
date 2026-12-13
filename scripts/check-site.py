"""Validate generated Pages entry points and local navigation (stdlib only)."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path('docs').resolve()
required = ['index.html', 'apidocs/index.html', 'summary.html', 'dependencies.html',
            'plugins.html', 'project-reports.html', 'surefire.html', 'jacoco/index.html']
for name in required:
    assert (root / name).is_file(), f'Missing {name}'
assert 'LETI' in (root / 'index.html').read_text(), 'README content missing'
assert 'Battleship' in (root / 'index.html').read_text()

class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ('href', 'src') or not value:
                continue
            url = urlsplit(value)
            if url.scheme or url.netloc or not url.path or url.path.startswith('/'):
                continue
            target = self.page.parent / unquote(url.path)
            assert target.exists(), f'{self.page.relative_to(root)}: broken link {value}'

for name in required:
    parser = Links()
    parser.page = root / name
    parser.feed(parser.page.read_text())
print('OK: presentation, Javadoc, Maven, test and coverage pages; local navigation')
