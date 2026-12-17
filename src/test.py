import shutil
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
 t=b.new_page();t.on('pageerror',lambda e: print(e));t.set_content(Path('../docs/index.html').read_text())
 assert t.evaluate("""Array.from(document.links).every(a=>!a.getAttribute('href').startsWith('#')||!a.hash||document.getElementById(a.hash.slice(1)))""")
 assert t.locator("#referencias ol > li").count()==9 and t.locator("#glosario details").count()==5
 assert "249 de 261" not in t.inner_text("body") and "Comparar entornos" not in t.inner_text("body")
 for w in [1280,360]:
  t.set_viewport_size(dict(width=w,height=780))
  assert t.evaluate('document.body.scrollWidth')==w
  t.locator('#perfil svg').press('ArrowRight')
  print(t.locator('#lectura').inner_text())
 print(t.evaluate('''()=>{let count=0;for(let k of keys){$('zona').value=zone(k);stations();$('est').value=k;for(let m=-1;m<10;m++){$('mes').value=m;$('mes').onchange();if(document.querySelectorAll('svg[role=slider]').length!==2||document.querySelector('#comparar')||document.body.scrollWidth>360||$('ficha').textContent.includes('undefined'))throw Error(k);count++}}return count}'''))
 with t.expect_download() as f:t.click('#csv')
 print(f.value.suggested_filename,len(f.value.path().read_text().splitlines()))
