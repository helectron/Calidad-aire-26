"""Construye la edición autónoma a partir de los archivos versionados."""
import json
from pathlib import Path
from subprocess import run
from sys import executable

src = Path(__file__).resolve().parent
run([executable, 'geografia.py'], cwd=src, check=True)
html = (src / 'plantilla.html').read_text(encoding='utf-8')
for token, name in [('DATOS_AQUI','datos'), ('NOMBRES','nombres'), ('GEO_AQUI','geo')]:
    content = (src / f'{name}.json').read_text(encoding='utf-8')
    json.loads(content)
    assert html.count(token) == 1
    html = html.replace(token, content.replace('</', '<\\/'))
(src.parent / 'docs/index.html').write_text(html, encoding='utf-8')
