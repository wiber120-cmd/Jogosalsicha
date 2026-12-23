"""Run the exact V017 image preparation (including matte removal) once at build time."""
from pathlib import Path
import re,base64,io,struct
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path('web')
s=(p/'spectacle.html').read_text()
s=s[:s.index('try{let rec=JSON.parse')]
s=s.replace('if(Module._boot())return fail()', 'window.art=[];')
i=s.index(' const ptr=Module._artData()')
s=s[:i]+''' window.art[id]=dst
'''+s[s.index('\n}',i):]
s+='''window.done=true
}catch(e){window.failArt=String(e)}},0)}}
Module.onRuntimeInitialized()
</script>'''
for token,key in [('ARCH_ART','arch17'),('TILE_ART','tile17'),('MIDWAY_ART','midway17'),('GARDEN_ART','items16'),('HORIZON_ART','sky16'),('NPC_ART','npc'),('BOSS_ART','boss'),('PARK_ART','sets'),('OBJ15','objects15'),('SUN15','sun15'),('TENT15','tent15'),('MOON15','moon15'),('FIN15','final15'),('COVERDATA','cover')]:
 s=s.replace(token,(p/(key+'.b64')).read_text().strip())
Path('atlas.html').write_text(s)
root=Path('assets/circo')
root.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw, (root/'arte.bin').open('wb') as f:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
 page=b.new_page(offline=True)
 page.on('pageerror',lambda e:print(e))
 page.goto(Path('atlas.html').resolve().as_uri())
 page.wait_for_function('window.done||window.failArt')
 assert not page.evaluate('window.failArt'), page.evaluate('window.failArt')
 f.write(b'SALSA017')
 for n in range(93):
  data=page.evaluate('n=>window.art[n].toDataURL().split(",")[1]',n)
  im=Image.open(io.BytesIO(base64.b64decode(data))).convert('RGBA')
  if n==92:
   icon=Image.open(io.BytesIO(base64.b64decode((p/'cover.b64').read_text()))).convert('RGB')
   icon.crop((440,0,1260,820)).resize((512,512),Image.Resampling.LANCZOS).save('icon0.png')
  elif 87<=n<=90: assert im.size==(512,512)
  else:
   limit=384 if n<20 else 640 if n<30 else 400 if n<46 else 1024 if n<67 else 512 if n<75 else 960 if n<79 else 448 if n<87 else 1024
   im.thumbnail((limit,limit),Image.Resampling.LANCZOS)
  f.write(struct.pack('<III',n,*im.size))
  f.write(im.tobytes('raw','BGRA'))
 print('93 native textures',f.tell())
 b.close()
