#define main oldmain
#include "console.cpp"
#undef main
#include <cassert>
int main(){
 initHub();
 initActors(g);
 for(int j=0;j<29;j++){
 stage(-1);Spot p=j<20?portals[j]:fairs[j-20];
 g.hx=p.x;g.hz=p.z+130;Input walk{};walk.y=-6;
 for(int i=0;i<24;i++)update(g,walk);
 Input a{};a.action=true;update(g,a);
 if(j<20)assert(g.mode==1&&g.level==j);
 else if(j<28)assert(g.mode==3&&g.fair==j-20);else assert(g.mode==2);}
 puts("PASS actual walk and activate 29 destinations");
 stage(-1);g.hx=0;g.hz=735;
 for(int j=0;j<5;j++){
 update(g,Input{});Input a{};a.action=true;update(g,a);assert(g.ride);
 for(int i=0;i<180;i++)update(g,Input{});
 assert(g.hx==stops[(j+1)%5].x&&g.hz==stops[(j+1)%5].z);}
 puts("PASS 5 train stops");
 for(int j=0;j<20;j++)for(int i=0;i<j;i++)assert(std::fabs(portals[i].x-portals[j].x)>=460);
 for(int j=0;j<9;j++){g.hx=fairs[j].x;g.hz=fairs[j].z;assert(booth(g)==j);}
 for(int j=3;j<=7;j++){
 for(int seed=0;seed<=400;seed++){
 g.tick=seed;stage(25+j);assert(g.mode==3&&g.fair==j);int c=g.coins;
 fairUpdate(g,Input{},true,false);
 for(int t=0;t<4000&&g.round==1;t++){
 Input i{};bool a=false;
 if(j==3)a=g.timer==period(g.tries)-20;
 if(j==4&&g.timer>(g.points+3)*39+20&&!g.axis){
 int d=note(g,g.shot)-g.lane;
 if(d)i.x=(d+3)%3==1?5:-5;else a=true;}
 if(j==5)i.action=g.timer>0&&g.cart<target(g)-310;
 if(j==6)i.x=g.bx>g.cart?5:-5;
 if(j==7)a=g.timer+1==beat(g.tries);
 fairUpdate(g,i,a,false);
 }
 assert(g.round==2&&g.flash&&g.coins==c+25);
 fairUpdate(g,Input{},false,false);assert(g.coins==c+25);
 fairUpdate(g,Input{},false,true);assert(!g.mode);
 }
 printf("pass %d x401\n",j);}
}
