#include <initializer_list>
#include <algorithm>
#include <chrono>
#include <cassert>
#define main oldmain
#include "console.cpp"
#undef main
using Timer20=std::chrono::steady_clock;
static unsigned shot[1080][1920];
int main(){
 assert(boot()==0&&loadPack());
 int width,height;SDL_GetRendererOutputSize(r,&width,&height);assert(width==1920&&height==1080);
 double total=0;int n=0;double draws[90];
 for(int id:{20,22,23,24,28,29,30,31,32,0,59,90}){
  stage(id==90?-1:id);
  if(id==90){g.trophies[4]=true;g.completed=1;}
  if(g.mode==3)g.round=1;
  if(id==59){g.bossHp=5;g.bossMode=1;}
  for(int j=-8;j<90;j++){
   if(id<20){g.px=210+4*(j+8);g.follow=clampf(g.px-340,0,800);g.anim.phase+=.1f;g.anim.weight=.8f;}
   else if(id==59){g.bossTimer=40-j%40;g.bossMode=1;}
   if(g.mode>=2)update(g,Input{});else g.tick++;
   auto start=Timer20::now();
   if(g.mode==3)fairDraw(r,g);else if(g.mode==2)miniDraw(r,g);else if(g.mode==1)phaseDraw(r,g);else hubDraw(r,g);
   if(j==-3){
    assert(!SDL_RenderReadPixels(r,nullptr,SDL_PIXELFORMAT_ARGB8888,shot,1920*4));
    char name[64];std::snprintf(name,64,"scene%d.bgra",id);
    FILE *fp=fopen(name,"wb");assert(fp);fwrite(shot,1,sizeof(shot),fp);fclose(fp);
   }
   auto drawn=Timer20::now();SDL_RenderPresent(r);
   if(j>=0){
    draws[j]=std::chrono::duration<double,std::milli>(drawn-start).count();
    total+=std::chrono::duration<double,std::milli>(Timer20::now()-start).count();n++;}
  }
  std::sort(draws,draws+90);
  printf("BENCH id=%d draw median=%.3f p95=%.3f ms\n",id,draws[45],draws[85]);
 }
 printf("BENCH 1080 frames with present %.3f ms/frame\n",total/n);
}
