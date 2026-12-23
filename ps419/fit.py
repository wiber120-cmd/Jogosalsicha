from pathlib import Path
p=Path('game/console.cpp')
s=p.read_text()
a=s.index(' w=SDL_CreateWindow(')
b=s.index(' tex[0]=spriteTexture',a)
s=s[:a]+''' // Keep all game coordinates in 16:9, independent of the display buffer.
 const int displayW=1920,displayH=1080;
 SDL_SetHint(SDL_HINT_RENDER_SCALE_QUALITY,"1");
 for(int attempt=0;attempt<3&&!r;attempt++){
  Uint32 flags=attempt==0?SDL_WINDOW_FULLSCREEN:attempt==1?SDL_WINDOW_FULLSCREEN_DESKTOP:SDL_WINDOW_BORDERLESS;
  w=SDL_CreateWindow("Salsicha - O Reino Magico do Circo",0,0,displayW,displayH,flags);
  if(!w)continue;
  r=SDL_CreateRenderer(w,-1,SDL_RENDERER_ACCELERATED|SDL_RENDERER_PRESENTVSYNC);
  if(!r)r=SDL_CreateRenderer(w,-1,SDL_RENDERER_SOFTWARE);
  if(r&&SDL_RenderSetLogicalSize(r,W,H)<0){SDL_DestroyRenderer(r);r=nullptr;}
  if(!r){SDL_DestroyWindow(w);w=nullptr;}
 }
 if(!r){SDL_Quit();return 3;}
 SDL_SetRenderDrawBlendMode(r,SDL_BLENDMODE_BLEND);
''' +s[b:]
s=s.replace('PS4    1.18','PS4    1.19')
s=s.replace('static bool loadPack(){','''
struct Direct19 {
 unsigned long long stamp=0;
 unsigned last=0;
 bool timed=false,started=false;
 bool fresh(bool connected,unsigned long long t,unsigned now){
  if(!connected){started=timed=false;stamp=0;return false;}
  if(!started||stamp!=t){if(started&&t&&stamp)timed=true;stamp=t;last=now;started=true;}
  return !timed||now-last<180;
 }
 static int axis(int v){return (v-128)*256;}
 void decode(Input&out,bool &menu,unsigned buttons,int x,int y,int right,bool level,bool digital,bool camera){
  out=Input{};
  int dx=5*(!!(buttons&0x20)-!!(buttons&0x80));
  int dy=5*(!!(buttons&0x40)-!!(buttons&0x10));
  out.jump=buttons&0x4000;out.action=buttons&0xa000;out.back=buttons&0x1000;
  out.crouch=buttons&0x400;out.run=buttons&0x800;menu=buttons&8;
  sticks.apply(out,axis(x),axis(y),axis(right),dx,dy,level,digital,camera);
 }
};
#if defined(__FreeBSD__) || defined(__ORBIS__) || defined(PS4_NATIVE_PAD)
#include <orbis/Pad.h>
#include <orbis/UserService.h>
static bool poll19(Input& out,bool& menu,bool level,bool camera){
 static Direct19 ctl;
 static int handle=-1;
 static bool used=false,init=false;
 static Uint32 retry=0;
 Uint32 now=SDL_GetTicks();
 if(handle<0&&int(now-retry)>=0){
  if(!init){sceUserServiceInitialize(nullptr);scePadInit();init=true;}
  int32_t uid=-1;
  if(sceUserServiceGetInitialUser(&uid)>=0){
   handle=scePadGetHandle(uid,0,0);
   if(handle<0)handle=scePadOpen(uid,0,0,nullptr);
  }
  retry=now+800;
 }
 OrbisPadData d{};
 bool read=handle>=0&&scePadReadState(handle,&d)>=0;
 if(!read&&handle>=0){handle=-1;retry=now+400;}
 if(!ctl.fresh(read&&d.connected,d.timestamp,now)){
  if(used){out=Input{};menu=false;sticks=Controls18{};}
  return used;
 }
 if(!used){used=true;sticks=Controls18{};}
 ctl.decode(out,menu,d.buttons,d.leftStick.x,d.leftStick.y,d.rightStick.x,level,digitalOnly,camera);
 return true;
}
#endif
static bool loadPack(){''')
s=s.replace('  sticks.apply(in,ax,ay,rx,dx,dy,','''#if defined(__FreeBSD__) || defined(__ORBIS__) || defined(PS4_NATIVE_PAD)
  if(!poll19(in,menuKey,!paused&&g.mode==1,freeCam&&!paused&&!g.mode))
#endif
  sticks.apply(in,ax,ay,rx,dx,dy,''')
s=s.replace('int delta=raw-center,m=std::abs(delta);','''if(std::abs(raw)<=7000){active=false;return 0;}
  int delta=raw-center,m=std::abs(delta);''')
s=s.replace('if(m<=(active?7300:9800))','if(m<=(active?8500:10500))')
s=s.replace('if(dx||dy||digital){lx=dx;ly=dy;}', '''if(dx||dy||digital){lx=dx;ly=dy;}''')
s=s.replace(' Uint32 current=SDL_GetTicks();',''' if(!in.x){g.vx=0;g.hvx=0;}
 if(!in.y)g.hvz=0;
 Uint32 current=SDL_GetTicks();''')
s=s.replace('static int smokeTest(){','''static int smokeTest(){
 {
  State test{};Direct19 control;Input in{};bool menu=false;
  for(int mode=0;mode<=1;mode++){
   if(mode)setupLevel(test,0);else{initActors(test);hubReturn(test);}
   for(int method=0;method<2;method++){
    sticks=Controls18{};
    for(int k=0;k<15;k++)control.decode(in,menu,0,128,128,128,mode,false,false);
    float initial=mode?test.px:test.hx;
    for(int k=0;k<18;k++){
     control.decode(in,menu,method?0x20:0,method?128:255,128,128,mode,false,false);
     update(test,in);
    }
    float stop=mode?test.px:test.hx;if(stop<=initial)return 90;
    for(int k=0;k<45;k++){
     control.decode(in,menu,0,127+k%3,128,128,mode,false,false);update(test,in);
     if(in.x||(mode?test.px:test.hx)!=stop)return 91;
    }
   }
  }
  if(!control.fresh(true,1,0)||!control.fresh(true,2,20)||control.fresh(true,2,201)||control.fresh(false,3,202))return 92;
  puts("PASS release on next tick, D-pad and stick, park and stage, stale data and disconnect");
 }''')
p.write_text(s)
