#define main oldmain
#include "console.cpp"
#undef main
#include <cassert>
int main(){
 initHub();initActors(g);Input i{};Controls18 pad;
 for(int k=0;k<900;k++){
  pad.apply(i,11500+k%1000,-8300,32767,0,0,false,false,false);
  assert(!i.x&&!i.y&&!i.turn);update(g,i);
 }
 assert(!g.yaw&&g.hx==0);
 pad.apply(i,-31000,-8300,32767,0,0,false,false,false);assert(i.x<0&&!i.turn);
 pad.gate();stage(0);
 for(int k=0;k<120;k++){pad.apply(i,32000,-8300,32767,0,0,true,false,false);update(g,i);assert(g.px==72);}
 pad.apply(i,11500,-8300,0,0,0,true,false,false);
 pad.apply(i,32767,-8300,0,0,0,true,false,false);update(g,i);assert(g.vx>0);
 pad.apply(i,-32768,-8300,0,0,0,true,false,false);update(g,i);assert(g.vx<0);
 float start=g.px;
 for(int k=0;k<100;k++){pad.apply(i,11500,-8300,0,0,0,true,false,false);update(g,i);assert(!g.vx&&g.px==start);}
 pad.apply(i,32000,-30000,0,-5,0,true,true,false);assert(i.x==-5&&!i.y);
 pad.apply(i,32000,-30000,0,0,0,true,true,false);assert(!i.x&&!i.y);
 for(int n=0;n<20;n++){stage(n);for(int k=0;k<120;k++)update(g,Input{});assert(g.px==72);}
 puts("PASS neutral, camera lock, digital override, gate, reverse, stop, idle on 20 stages");
}
