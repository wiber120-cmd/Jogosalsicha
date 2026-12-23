#include <initializer_list>
#define main oldmain
#include "console.cpp"
#undef main
#include <cassert>
#include <chrono>
int main(){
 assert(!boot());assert(loadPack());
 for(int i:{0,5,11,19}){
 stage(i==19?59:i);
 for(int k=0;k<6;k++){phaseDraw(r,g);SDL_RenderPresent(r);}
 auto t=std::chrono::steady_clock::now();
 for(int k=0;k<100;k++){g.tick++;g.follow+=1;phaseDraw(r,g);SDL_RenderPresent(r);}
 printf("BENCH stage %d %.3f ms/frame\n",i+1,std::chrono::duration<double,std::milli>(std::chrono::steady_clock::now()-t).count()/100.);
 }
}
