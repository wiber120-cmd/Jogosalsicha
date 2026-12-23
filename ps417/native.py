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
s+=Path('ps417/console.h').read_text().replace('/app0/assets/circo/arte.bin','/app0/arte.bin')
loop=old[old.index(' soundStart();SDL_GameController*pad'):old.index('  Uint32 current=SDL_GetTicks();acc+=60')]
loop=loop.replace('State g;initHub();initActors(g);','').replace('bool running=true;','bool running=true;bool menuKey=false;')
loop=loop.replace('in.back|=SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_Y)||SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_START);','in.back|=SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_Y);menuKey=SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_START);')
loop=loop.replace('if(b>5)in.run','if(b>9)menuKey=SDL_JoystickGetButton(joy,9);if(b>4)in.crouch=SDL_JoystickGetButton(joy,4);if(b>5)in.run')
loop=loop.replace('while(running){','while(running){menuKey=false;')
s+=loop+Path('ps417/tick.h').read_text()
s=s.replace(',114*std::sin(t)}',',float(114*std::sin(t))}').replace(',24*std::sin(t)}',',float(24*std::sin(t))}').replace('std::abs(g.px-q.x)','std::fabs(g.px-q.x)')
Path('game/console.cpp').write_text(s)
