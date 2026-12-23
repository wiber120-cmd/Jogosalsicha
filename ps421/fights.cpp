#define main oldmain
#include "console.cpp"
#undef main
#include <cassert>
int main(){
 initHub();initActors(g);
 Input hold{};hold.action=true;
 for(int i=0;i<20;i++){
  stage(i);g.puzzle=3;g.px=ARENA+120;
  int before=g.completed,frames=0;
  while(!g.won&&frames++<420)update(g,hold);
  printf("Boss %d -> %d ticks, HP %d\n",i+1,frames,g.bossHp);
  assert(g.won&&g.bossHp==0&&g.trophies[i]&&g.completed==before+1);
  update(g,Input{});update(g,hold);assert(!g.mode&&g.trophies[i]);
  stage(i+40);
  for(int j=0;j<420&&!g.won;j++)update(g,hold);
  assert(g.won&&g.completed==before+1);
 }
 assert(saveMedals(g,"progress-test.bin"));
 State t;assert(loadMedals(t,"progress-test.bin")&&t.completed==20);
 for(bool completed:t.trophies)assert(completed);
 State f;f.trophies[4]=true;f.trophies[17]=true;
 assert(saveMedals(f,"progress-test.bin")&&loadMedals(t,"progress-test.bin"));
 assert(t.completed==2&&t.trophies[4]&&t.trophies[17]&&!t.trophies[0]);
 std::remove("progress-test.bin");
 for(int mode=1;mode<=3;mode++)for(int kind=0;kind<2;kind++){
  stage(4);g.px=ARENA+120;g.puzzle=3;g.bossMode=mode;g.bossTimer=30;
  int hp=g.bossHp;
  g.shots[0]={g.bossX,float(FLOOR-40),0,0,true,kind?2:0,g.px};
  update(g,Input{});assert(g.bossHp==hp-1-kind);
 }
 puts("PASS all 20 story bosses and 20 training fights using held action, medal restore, damage in all states");
}
