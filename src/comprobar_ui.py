import shutil
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
 t=b.new_page();t.on('pageerror',lambda e: print(e));t.set_content(Path('../docs/index.html').read_text())
 t.set_viewport_size(dict(width=360,height=780))
 print(t.evaluate('[stats.length,stats.map(x=>x[0]),ref.length,B.length]'))
 t.fill('#busca','aguas frias');print(t.locator('#opciones').inner_text())
 t.locator('#opciones button').first.click(timeout=1500)
 t.click('#resultado button');print(t.inner_text('#ficha'))
 t.click('#quimica button:last-child');print(t.inner_text('#pista'))
 t.click('#play');t.wait_for_timeout(950);t.click('#play');print(t.inner_text('#horaValle'))
 t.click('#distancias button');print(t.locator('#opciones button').count())
