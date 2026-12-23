from pathlib import Path
s=Path('game/browser.cpp').read_text()
old=Path('game/main.cpp').read_text()
s=s[:s.index('EMSCRIPTEN_KEEPALIVE int stats(')]+'}\n'
s=s.replace('#include <emscripten.h>','').replace('EMSCRIPTEN_KEEPALIVE ','')
s=s[:s.index(' for(int j=0;j<w*h;j++){unsigned a=pixels')] + s[s.index(' if(id<10||id>=67){'):]
s=s.replace('pixels[2048*1152]','pixels[1024*1024]').replace('w>2048||h>1152','w*h>1024*1024')
s=s.replace('SDL_Init(SDL_INIT_VIDEO)','SDL_Init(SDL_INIT_VIDEO|SDL_INIT_JOYSTICK|SDL_INIT_GAMECONTROLLER)').replace('SDL_CreateRenderer(w,-1,SDL_RENDERER_ACCELERATED)','SDL_CreateRenderer(w,-1,SDL_RENDERER_ACCELERATED|SDL_RENDERER_PRESENTVSYNC)')
s=s.replace('MAX_RW=1280,MAX_RH=720','MAX_RW=960,MAX_RH=540').replace('RW=1280,RH=720','RW=800,RH=450').replace('focal=880.f','focal=550.f').replace('RW<1280','RW<960').replace('ms>15','ms>21').replace('ms<9?fastFrames','ms<12?fastFrames')
s=s.replace('constexpr int S=352,N=26','constexpr int S=352,N=20')
s=s.replace('static bool visible(float x,float margin=850)','static bool visible(float x,float margin=850)')
s=s.replace('if(!im.p||outside({pos.x,pos.y+height/2,pos.z},height*1.1f))return;', '''if(!im.p||outside({pos.x,pos.y+height/2,pos.z},height*1.1f))return;
 if(!playerLayer&&camera(pos).d>1080){billboard(im,pos,height,face,0);return;}''')
s=s.replace('std::max(close,','std::fmax(close,').replace('std::max(0,int(c.y-h))','clampi(int(c.y-h),0,RH)').replace('std::max(0,int(c.x-w))','clampi(int(c.x-w),0,RW)').replace('#include <algorithm>','')
s=s.replace('static SDL_Renderer*r;\nstatic State g;', 'static SDL_Window *w;static SDL_Renderer*r;\nstatic State g;').replace('SDL_Window*w=SDL_CreateWindow','w=SDL_CreateWindow')
s=s.replace('int boot(){','int boot(){')
s+=Path("ps418/pad.h").read_text()
s+=Path('ps418/console.h').read_text().replace('/app0/assets/circo/arte.bin','/app0/arte.bin')
loop=old[old.index(' soundStart();SDL_GameController*pad'):old.index('  Uint32 current=SDL_GetTicks();acc+=60')]
loop=loop.replace('State g;initHub();initActors(g);','').replace('bool running=true;','bool running=true;bool menuKey=false;')
loop=loop.replace('in.back|=SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_Y)||SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_START);','in.back|=SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_Y);menuKey=SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_START);')
loop=loop.replace('if(b>5)in.run','if(b>9)menuKey=SDL_JoystickGetButton(joy,9);if(b>4)in.crouch=SDL_JoystickGetButton(joy,4);if(b>5)in.run')
loop=loop.replace('while(running){','while(running){menuKey=false;')
loop=loop[:loop.index("  SDL_JoystickUpdate();")]+Path("ps418/input.h").read_text()
s+=loop+Path('ps418/tick.h').read_text()
s=s.replace(',114*std::sin(t)}',',float(114*std::sin(t))}').replace(',24*std::sin(t)}',',float(24*std::sin(t))}').replace('std::abs(g.px-q.x)','std::fabs(g.px-q.x)')
def swap(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
swap('static void phaseDraw(',Path('ps418/cache.h').read_text()+'\nstatic void phaseDraw(')
swap('SDL_Rect panorama={-cam/36,0,W+240,720};','')
start=s.index(' SDL_RenderCopyEx(r,scenery[scene]')
s=s[:start]+' scenery18(r,scene,cam);\n if(g.level>=5&&g.level<10){\n'+s[s.index('  for(int j=0;j<4;j++){',start):]
swap(' SDL_Texture*t=SDL_CreateTexture(r,SDL_PIXELFORMAT_ARGB8888,SDL_TEXTUREACCESS_STATIC,w,h);',''' if(id>=46&&id<67){
 auto &im=backgrounds[id-46];im.w=w;im.h=h;im.src=(unsigned*)std::malloc(w*h*4);
 if(!im.src)return 0;
 std::memcpy(im.src,pixels,w*h*4);return 1;}
 SDL_Texture*t=SDL_CreateTexture(r,SDL_PIXELFORMAT_ARGB8888,SDL_TEXTUREACCESS_STATIC,w,h);''')
swap('backdrop(r,scenery[1])','backdrop(r,levelTex[1])')
swap('soundStop();park3d::release();','soundStop();park3d::release();for(auto& im:backgrounds)std::free(im.src);')
swap('SDL_RenderCopyEx(r,guiFont,&src,&dst,0,nullptr,SDL_FLIP_NONE)','SDL_RenderCopy(r,guiFont,&src,&dst)')
swap('SDL_RenderCopyEx(r,props[id],nullptr,&d,tilt,nullptr,flip?','if(!flip&&std::fabs(tilt)<10)SDL_RenderCopy(r,props[id],nullptr,&d);else SDL_RenderCopyEx(r,props[id],nullptr,&d,tilt,nullptr,flip?')
swap('for(int j=0;j<40;j++){\n int x=(j*223','for(int j=0;j<18;j++){\n int x=(j*223')
swap('softEllipse(r,x,y,25,25,0xFFBC33,66);','')
swap('if(a<1||b<1)return;color(r,c,alpha);','if(a<1||b<1||x+a<0||x-a>=W||y+b<0||y-b>=H)return;color(r,c,alpha);')
swap('shadow(r,x,FLOOR,20,5);','softEllipse(r,x,FLOOR,24,6,0x241222,105);')
swap('shadow(r,x,FLOOR,32,6);','softEllipse(r,x,FLOOR,32,6,0x241222,103);')
swap('if(g.mode==0){\n  if(tour','if(g.mode==0){\n  if(tour')
swap('g.vx=(i.x&&!g.grab)?g.vx+(target-g.vx)*(g.grounded?.32f:.22f):0;', 'g.vx=(i.x&&!g.grab)?(target*g.vx<0?target*.6f:g.vx+(target-g.vx)*(g.grounded?.55f:.36f)):0;')
swap('g.crouch?.52f:i.run?', 'g.crouch?.52f:i.run?')
swap('if(!g.mode&&g.tick<420)', 'if(!g.mode&&g.tick<420)')
Path('game/console.cpp').write_text(s)
