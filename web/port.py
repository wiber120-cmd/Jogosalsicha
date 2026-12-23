from pathlib import Path
s=Path('game/main.cpp').read_text()
head=s[:s.index('int main(int argc')]
init=s[s.index(' if(SDL_Init(SDL_INIT_VIDEO'):s.index(' soundStart();SDL_GameController')]
init=init.replace('SDL_INIT_VIDEO|SDL_INIT_JOYSTICK|SDL_INIT_GAMECONTROLLER','SDL_INIT_VIDEO').replace('SDL_Renderer*r=SDL_CreateRenderer','r=SDL_CreateRenderer').replace('SDL_RENDERER_ACCELERATED|SDL_RENDERER_PRESENTVSYNC','SDL_RENDERER_ACCELERATED')
s=head+'''
#include <emscripten.h>
static SDL_Renderer*r;
static State g;
extern "C" {
EMSCRIPTEN_KEEPALIVE int boot(){
 bool smoke=true;
'''+init+'''
 initHub();initActors(g);return 0;
}
EMSCRIPTEN_KEEPALIVE void music(int on){if(!audioDevice&&on)soundStart();if(audioDevice)SDL_PauseAudioDevice(audioDevice,!on);}
EMSCRIPTEN_KEEPALIVE void stage(int id){hubReturn(g);if(id>=0&&id<10)setupLevel(g,id);if(id==10)talk(g,5);if(id==11){g.hz=g.cameraZ=1370;g.hx=g.camera=-225;} }
EMSCRIPTEN_KEEPALIVE int stats(int id){switch(id){case 0:return g.mode;case 1:return g.coins;case 2:return g.completed;case 3:return g.hx;case 4:return g.hz;case 5:return g.px;case 6:return g.jumpZ;case 7:return g.level;case 8:return g.totalJumps;case 9:return g.tick;default:return 0;}}
EMSCRIPTEN_KEEPALIVE int medals(){int v=0;for(int i=0;i<10;i++)if(g.trophies[i])v|=1<<i;return v;}
EMSCRIPTEN_KEEPALIVE void restore(int mask){for(int i=0;i<10;i++)if(mask&(1<<i)){g.trophies[i]=true;g.completed++;}}
EMSCRIPTEN_KEEPALIVE void play(int x,int y,int b,int turn,int ticks){
 Input in={x,y,bool(b&1),bool(b&2),bool(b&4),bool(b&8),bool(b&16),turn};
 SDL_Event event;while(SDL_PollEvent(&event)){}
 for(int i=0;i<ticks;i++)updateWithSound(g,in);
 if(!g.mode)hubDraw(r,g);else if(g.mode==1)phaseDraw(r,g);else miniDraw(r,g);
 SDL_RenderPresent(r);
}
}
int main(){return 0;}
'''
for a,b in [('QUADRADO OU CIRCULO','ACAO'),('QUADRADO/CIRCULO','ACAO'),('QUADRADO','ACAO'),('TRIANGULO','VOLTAR'),('DIREITO - CAMERA    VOLTAR - RECENTRAR    R1 - CORRER    X - PULAR','CAMERA Q/R    VOLTAR - RECENTRAR    SHIFT - CORRER    ESPACO - PULAR'),('X - PULAR','PULAR'),('APERTE X','PULE')]:s=s.replace(a,b)
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub('struct State {','struct State {int fair=0,round=0,tries=0,timer=0,points=0,flash=0,seed=0;float cart=640;bool extra=true;')
sub('static void update(State&g,const Input&i){',Path('web/festival.h').read_text()+'\nstatic void update(State&g,const Input&i){')
sub('if(g.stampTimer)g.stampTimer--;','if(g.stampTimer)g.stampTimer--;if(act&&booth(g)>=0){enterFair(g,booth(g));return;}')
sub(' if(g.mode==2){if(back)', ' if(g.mode==3){fairUpdate(g,i,act,back);return;}\n if(g.mode==2){if(back)')
sub('else miniDraw(r,g);','else if(g.mode==3)fairDraw(r,g);else miniDraw(r,g);')
sub('if(id==10)talk(g,5);','if(id>=12&&id<15)enterFair(g,id-12);if(id==10)talk(g,5);')
sub('case 9:return g.tick;', 'case 9:return g.tick;case 10:return g.round;case 11:return g.points;case 12:return g.fair;case 13:return g.puzzle;case 14:return g.py;case 15:return g.timer;')
sub('int RW=800,RH=450','int RW=960,RH=540')
sub('float focal=550.f','float focal=660.f')
sub('skyline();vista();plaza(g);','''skyline();vista();plaza(g);
 for(int j=0;j<3;j++){
  float x=fairs[j].x,z=fairs[j].z;
  if(outside({x,40,z},92))continue;
  disc({x,1,z},39,32,0xA64A3A,20);disc({x,1.5f,z},36,29,neon[j],20);
  cub({x,2,z},51,29,30,0x9C2546);cub({x,30,z},58,4,36,0xFFB74F,true);
  for(int k=-1;k<=1;k+=2)cub({x+k*23,34,z},3,36,3,0xFFCB68);
  for(int k=-3;k<4;k++)cub({x+k*9,68,z},9,9,43,k%2?neon[j]:0xAA3041,true);
  ball({x,50+std::sin(g.tick*.08f)*3,z},10,10,10,neon[j],7,true);
 }''')
sub('for(int n=0;n<8;n++)ellipse(r,mx(g.agents', 'for(int j=0;j<3;j++)star(r,mx(fairs[j].x),mz(fairs[j].z),6,neon[j]);for(int n=0;n<8;n++)ellipse(r,mx(g.agents')
sub(' int zoo=nearestAnimal(g);',''' int zoo=nearestAnimal(g);
 for(int j=0;j<3;j++){int x,y;auto f=fairs[j];if(distance(g.hx-f.x,g.hz-f.z)<430&&park3d::labelPos(f.x,104,f.z,x,y)&&y>135&&y<520){
 int w=int(std::strlen(titles[j]))*12+44;panel(r,x-w/2,y,w,34);star(r,x-w/2+15,y+17,8,neon[j]);center(r,x+7,y+7,titles[j],2,neon[j]);}}
 if(booth(g)>=0){panel(r,411,93,458,42);center(r,640,104,"ACAO PARA JOGAR   +25 MOEDAS",2,0xFFDD85);}''')
sub('if(zoo>=0||p>=0||n>=0||g.tick<240)','if(booth(g)<0&&(zoo>=0||p>=0||n>=0||g.tick<480))')
sub('CAMERA Q/R    VOLTAR - RECENTRAR    SHIFT - CORRER    ESPACO - PULAR','ESTRELAS NO MAPA - MINIJOGOS     PORTAIS DOURADOS - FASES     USE ACAO')
sub('g.level=lev;g.hp=3;', 'g.level=lev;g.extra=true;g.hp=3;')
sub('250+i*325+(i%3)*18,heights[lev][i%5],width','250+i*325+int(61*std::sin((i+1)*(.55f+lev*.21f))),heights[lev][i%5]-(lev==3&&i%3==1?85:0),width')
sub('if(g.level==1||g.level==5||g.level==9)p.y','''if(g.level==1||g.level==9)p.x+=int(58*std::sin(g.tick*.036f+n));
 if(g.level==8||g.level==6){p.y+=int(47*std::sin(g.tick*.041f+n));p.x+=int(43*std::cos(g.tick*.041f+n));}
 if(g.level==1||g.level==5||g.level==9)p.y''')
sub(' if(!g.springCool&&!i.jump', ''' if(g.grounded)g.extra=true;
 if(jump&&g.jumpBuffer&&!g.grounded&&!g.coyote&&g.extra&&(doubleJump(g.level)||g.level==6)&&!g.grab){
  g.extra=false;g.jumpBuffer=0;g.totalJumps++;
  if(g.level==6){g.px=clampf(g.px+g.stageFace*132,30,g.puzzle<3?ARENA-30:END);g.vy=-8;}
  else g.vy=g.level==3?-16:-13;
 }
 if(g.level==5&&i.jump&&g.vy>3)g.vy=3;
 if(!g.springCool&&!i.jump''')
sub('if(g.grounded)g.coyote=7;','if(g.grounded){g.extra=true;g.coyote=7;}')
sub('g.vy=-18.5f;', 'g.vy=g.level==4?-21.f:-18.5f;')
sub('i.run?1.72f:1.15f','i.run?(g.level==7?2.20f:1.72f):1.15f')
sub('coinX[n],coinY[n],32)', 'coinX[n],coinY[n],g.level==0?91:g.level==8?58:32)')
sub('if(act&&g.puzzle<3&&std::fabs(g.px-(puzzleX(g.puzzle)))<62)','if(i.action&&g.puzzle<3&&std::fabs(g.px-puzzleX(g.puzzle))<80)')
sub('alphaBox(r,0,0,W,FLOOR,c,24);','''alphaBox(r,0,0,W,FLOOR,c,20);
 for(int j=0;j<4;j++){
 int x=165+320*j+int(105*std::sin(g.tick*.013f+j*2.7f))-cam%30;
 for(int k=0;k<12;k++)alphaBox(r,x-100+k*8,0,8,FLOOR,0xFFEBC2,k/2+2);
 softEllipse(r,x,FLOOR-4,96,11,0xFFC782,37);
 }
 for(int j=0;j<40;j++){
 int x=(j*223+g.tick/3+5000-cam/4)%1320-20,y=170+(j*71+g.tick/2)%418;
 if(j%6==0)star(r,x,y,3+(j+g.tick/12)%4,0xFFDC88);else box(r,x,y,3,3,j%2?0xFFC973:0xFFEFD7);
 }''')
sub('if(p.x+p.w>=cam&&p.x<cam+W)platformDraw(r,p.x-cam,p.y,p.w,c);','''if(p.x+p.w>=cam&&p.x<cam+W){
 int x=p.x-cam,y=p.y;
 if(g.level==1||g.level==5||g.level==9)for(int a=9;a<p.w;a+=p.w-18){
 int t=basePlatforms[n].x-cam+a;for(int k=0;k<(g.level==5?10:3);k++)line(r,t+k,0,x+a+k,y,g.level==5?0xDD3465:0xF9BB72);}
 if(g.level==4){line(r,x,y,x+p.w,y,0xFFE79A);line(r,x,y+2,x+p.w,y+2,0xC67B46);for(int u=0;u<=p.w;u+=p.w)ellipse(r,x+u,y,6,6,0xFFCE53);}
 else if(g.level==8){line(r,x+p.w/2,y,x+p.w/2,FLOOR,0xEEC876);ellipse(r,x+p.w/2,y+4,p.w/2,10,0xFFBB56);ellipse(r,x+p.w/2,y,p.w/2,6,0xFFF3D1);}
 else{platformDraw(r,x,y,p.w,c);if(g.level==2){ellipse(r,x+p.w/2,y+36,18,18,0x9C3344);ellipse(r,x+p.w/2,y+36,11,11,0xFFC35C);}}
 }''')
sub('PULAR   BAIXO - AGACHAR   ACAO - LUZES/ATAQUE   VOLTAR - PRACA','USE ACAO PARA ATIVAR AS LUZES')
pos=s.index(' panel(r,24,664',s.index('static void phaseDraw'))
s=s[:pos]+''' if(g.puzzle<3){
 int d=puzzleX(g.puzzle)-int(g.px);
 const char* help[]={"APROXIME-SE PARA ATRAIR MOEDAS","PULE DE NOVO NO AR","SALTE NAS PRANCHAS MOVEIS","PULE DE NOVO PARA SUBIR MAIS","USE O SALTO ALTO NAS CORDAS","SEGURE PULAR PARA FLUTUAR","PULE DE NOVO PARA TELEPORTAR","SEGURE CORRER PARA O TURBO","SALTE NOS PRATOS GIRATORIOS","SALTO DUPLO NOS TRAPEZIOS"};
 char info[88];std::snprintf(info,sizeof(info),"%s    %s %d M",help[g.level],d>0?"LUZ A DIREITA":"LUZ A ESQUERDA",std::abs(d)/10);
 panel(r,319,661,642,43);center(r,640,671,std::abs(d)<80?"ACAO PARA ACENDER A LUZ":info,2,std::abs(d)<80?0x80FFCB:0xFFDF9A);
 if(std::abs(d)<80){panel(r,434,174,412,41);center(r,640,185,"ACAO PARA ACENDER A LUZ",2,0x80FFCB);}
 }else''' +s[pos:].replace(' panel(r,24,664',' {panel(r,24,664',1).replace('2,0xFFF0CB);','2,0xFFF0CB);}',1)
Path('game/browser.cpp').write_text(s)
