from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib
p=Path('web')
html=Path('Salsicha_Web.html')
html.write_text((p/'shell.html').read_text().replace('COVERDATA',(p/'cover.b64').read_text()).replace('WASMDATA',Path('salsicha.js').read_text()))
print(hashlib.sha256(html.read_bytes()).hexdigest(),flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
 for touch in [False,True]:
  page=b.new_page(viewport={'width':844 if touch else 1280,'height':390 if touch else 720},offline=True,has_touch=touch,is_mobile=touch)
  page.set_default_timeout(9000)
  errors=[]
  page.on('pageerror',lambda e:(errors.append(str(e)),print('error',str(e)[:180],flush=True)))
  page.on('console',lambda e:print(e.text[:140],flush=True))
  page.goto(html.resolve().as_uri())
  page.wait_for_timeout(800)
  print(page.locator('#start').inner_text())
  page.screenshot(path='cover.jpg')
  def stats():return page.evaluate('Array.from({length:10},(_,i)=>Module._stats(i))')
  if touch:
   page.tap('#start')
   page.tap('[data-key=Space]')
   page.wait_for_function('Module._stats(8)>0')
   page.screenshot(path='mobile.jpg')
   page.tap('#pause')
   page.tap('#grid button:nth-child(2)')
   page.wait_for_function('Module._stats(0)===1')
   page.tap('[data-key=KeyV]')
   page.wait_for_function('Module._stats(0)===0')
   page.tap('#pause')
   page.tap('#grid button:nth-child(14)')
   page.tap('[data-key=KeyE]')
   page.wait_for_function('Module._stats(10)===1')
   page.screenshot(path='touch.jpg')
   print('pass mobile',stats())
  else:
   page.click('#start')
   page.wait_for_function('Module._stats(9)>4')
   page.screenshot(path='game.jpg')
   print(stats())
   page.keyboard.down('w')
   page.wait_for_function('Module._stats(4)<400')
   page.keyboard.up('w')
   page.keyboard.press('Space')
   page.wait_for_function('Module._stats(8)>0')
   print('movement',stats())
   for i in range(15):
    page.keyboard.press('Escape')
    page.click('#grid button:nth-child(%d)'%(i+2))
    page.wait_for_timeout(240)
    print('stage',i,stats(),flush=True)
    assert stats()[0]==(1 if i<10 else 2 if i==10 else 0 if i==11 else 3)
    if i>=12:
     assert page.evaluate('Module._stats(12)')==i-12
     page.keyboard.press('e')
     page.wait_for_function('Module._stats(10)===1')
     page.screenshot(path='fair%d.jpg'%i)
    if i<10:assert stats()[7]==i
    if not i:page.screenshot(path='level.jpg')
    if i==11:page.screenshot(path='zoo.jpg')
    page.keyboard.press('v')
    page.wait_for_function('Module._stats(0)===0')
   print('pass desktop')
  assert not errors
  page.close()
 b.close()
