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
 double total=0;int n=0;double draws[160];
 for(int id:{0,5,11,19,40,59}){
  stage(id);
  for(int j=-8;j<160;j++){
   if(id<20){g.px=210+4*(j+8);g.follow=clampf(g.px-340,0,800);g.anim.phase+=.1f;g.anim.weight=.8f;}
   else {g.bossTimer=40-j%40;g.bossMode=1;}
   g.tick++;
   auto start=Timer20::now();
   phaseDraw(r,g);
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
  std::sort(draws,draws+160);
  printf("BENCH id=%d draw median=%.3f p95=%.3f ms\n",id,draws[80],draws[151]);
 }
 printf("BENCH 960 frames with present %.3f ms/frame\n",total/n);
}
