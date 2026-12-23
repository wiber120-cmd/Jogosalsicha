#include <initializer_list>
#define main oldmain
#include "console.cpp"
#undef main
#include <cassert>
static unsigned pixels19[1080][1920];
static void checkEdges(){
 assert(!SDL_RenderReadPixels(r,nullptr,SDL_PIXELFORMAT_ARGB8888,pixels19,1920*4));
 for(int y:{0,1079})for(int x:{0,1919})assert((pixels19[y][x]&0xffffff)!=0x00ff01);
}
static void clearTest(){SDL_SetRenderDrawColor(r,0,255,1,255);SDL_RenderClear(r);}
int main(){
 assert(!boot());
 int width=0,height=0;
 assert(SDL_GetWindowFlags(w)&SDL_WINDOW_FULLSCREEN);
 assert(!SDL_GetRendererOutputSize(r,&width,&height));
 printf("DISPLAY %dx%d fullscreen\n",width,height);
 assert(width==1920&&height==1080);
 int lw,lh;SDL_RenderGetLogicalSize(r,&lw,&lh);assert(lw==1280&&lh==720);
 clearTest();box(r,0,0,W,H,0x121234);checkEdges();
 assert(loadPack());
 clearTest();menuDraw();checkEdges();
 for(int id=-1;id<60;id++){
  if(id>=34&&id<40)continue;
  stage(id);clearTest();
  if(!g.mode)hubDraw(r,g);else if(g.mode==1)phaseDraw(r,g);else if(g.mode==3)fairDraw(r,g);else miniDraw(r,g);
  checkEdges();SDL_RenderPresent(r);
 }
 puts("PASS 1920x1080 fullscreen edges, menu and 55 destinations");
}
