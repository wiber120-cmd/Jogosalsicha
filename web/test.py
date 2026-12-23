from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib
p=Path('web')
html=Path('Salsicha_Web.html')
html.write_text((p/'spectacle.html').read_text().replace('ARCH_ART',(p/'arch17.b64').read_text()).replace('TILE_ART',(p/'tile17.b64').read_text()).replace('MIDWAY_ART',(p/'midway17.b64').read_text()).replace('GARDEN_ART',(p/'items16.b64').read_text()).replace('HORIZON_ART',(p/'sky16.b64').read_text()).replace('NPC_ART',(p/'npc.b64').read_text()).replace('BOSS_ART',(p/'boss.b64').read_text()).replace('PARK_ART',(p/'sets.b64').read_text()).replace('OBJ15',(p/'objects15.b64').read_text()).replace('SUN15',(p/'sun15.b64').read_text()).replace('TENT15',(p/'tent15.b64').read_text()).replace('MOON15',(p/'moon15.b64').read_text()).replace('FIN15',(p/'final15.b64').read_text()).replace('COVERDATA',(p/'cover.b64').read_text()).replace('WASMDATA',Path('salsicha.js').read_text()))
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
   page.tap('[data-tab="1"]')
   page.tap('#grid button:nth-child(2)')
   page.wait_for_function('Module._stats(0)===1')
   page.tap('[data-key=KeyV]')
   page.wait_for_function('Module._stats(0)===0')
   page.tap('#pause')
   page.tap('[data-tab="3"]')
   page.tap('#grid button:nth-child(24)')
   page.tap('[data-key=KeyE]')
   page.wait_for_function('Module._stats(10)===1')
   page.screenshot(path='touch.jpg')
   for i in range(28,33):
    page.tap('#pause')
    page.tap('[data-tab="3"]')
    page.tap('#grid button:nth-child(%d)'%(i+2))
    page.wait_for_timeout(230)
    page.tap('[data-key=KeyE]')
    page.wait_for_function('Module._stats(10)===1')
    assert page.evaluate('Module._stats(12)')==i-25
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
   for i in range(28):
    page.keyboard.press('Escape')
    tab=1 if i<10 else 2 if i<20 else 0 if i in [21,25,26,27] else 3
    page.click('[data-tab="%d"]'%tab)
    page.click('#grid button:nth-child(%d)'%(i+2))
    page.wait_for_timeout(240)
    print('stage',i,stats(),flush=True)
    assert stats()[0]==(1 if i<20 else 2 if i==20 else 0 if i in (21,25,26,27) else 3)
    if 22<=i<=24:
     assert page.evaluate('Module._stats(12)')==i-22
     page.keyboard.press('e')
     page.wait_for_function('Module._stats(10)===1')
     page.screenshot(path='fair%d.jpg'%i)
    if i<20:assert stats()[7]==i
    if not i:
     page.screenshot(path='level.jpg')
     page.keyboard.down('d')
     page.wait_for_function('Module._stats(5)>175')
     page.keyboard.down('Space')
     page.wait_for_function('Module._stats(14)<515')
     page.screenshot(path='leap.jpg')
     page.keyboard.up('Space')
     page.keyboard.up('d')
     page.wait_for_function('Module._stats(14)>395')
     page.wait_for_timeout(200)
     before=stats()[5];page.wait_for_timeout(170);assert stats()[5]==before
     print('stage jump and brake passed')
    if i in (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,25,26,27):page.screenshot(path='scene%d.jpg'%i)
    page.keyboard.press('v')
    page.wait_for_function('Module._stats(0)===0')
   page.keyboard.down('w')
   page.wait_for_function('Module._stats(4)<2070')
   page.keyboard.up('w')
   page.keyboard.press('e')
   page.wait_for_function('Module._stats(20)>0')
   page.screenshot(path='ride.jpg')
   page.wait_for_function('Module._stats(20)===0',timeout=20000)
   assert stats()[3]==-3290
   for i in range(28,34):
    page.keyboard.press('Escape')
    page.click('[data-tab="3"]' if i<33 else '[data-tab="0"]')
    page.click('#grid button:nth-child(%d)'%(i+2))
    page.wait_for_timeout(290)
    if i<33:
     assert stats()[0]==3 and page.evaluate('Module._stats(12)')==i-25
     page.keyboard.press('e')
     page.wait_for_function('Module._stats(10)===1')
     page.screenshot(path='fair%d.jpg'%i)
    else:
     assert stats()[3]==3090
     page.screenshot(path='midway.jpg')
   print('pass 9 booths and midway')
   for i in range(20):
    page.keyboard.press('Escape')
    page.click('[data-tab="4"]')
    page.locator('#grid button[data-group="4"]').nth(i).click()
    page.wait_for_timeout(125)
    assert stats()[7]==i and page.evaluate('Module._stats(22)')==1
    if i in (0,4,19):page.screenshot(path='boss%d.jpg'%i)
   print('pass 20 boss rehearsals')
   print('pass desktop + train',stats())
  assert not errors
  page.close()
 b.close()
