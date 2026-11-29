"""Builds pwgen.html: one self-contained file (fonts and word list inlined), works offline."""
import base64, re, pathlib
root = pathlib.Path(__file__).parent
css = (root / 'vendor' / 'nxt-ui.css').read_text()
css = re.sub(r"url\('\./fonts/([^']+)'\)",
             lambda m: "url(data:font/woff2;base64,%s)" % base64.b64encode((root / 'vendor' / 'fonts' / m.group(1)).read_bytes()).decode(), css)
words = ' '.join(w.replace('-', '') for w in (root / 'assets' / 'eff-words.txt').read_text().split())
out = (root / 'src' / 'pwgen.src.html').read_text().replace('/*@@KIT@@*/', css).replace('@@WORDS@@', words)
(root / 'pwgen.html').write_text(out)
print('pwgen.html', len(out), 'bytes')
