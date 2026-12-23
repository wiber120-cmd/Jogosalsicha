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
def extend(label,values):
 global s
 line=next(i for i in s.splitlines() if label+'[10]={' in i)
 sub(line,line.replace('[10]','[20]').replace('};',','+values+'};'))
extend('names','"CANHAO","LIRA DE GELO","DIABOLO","ORQUESTRA","ANEL DE FOGO","PERNAS DE PAU","ALGODAO DOCE","CARROSSEL","NAVIO PIRATA","BAILE REAL"')
extend('bosses','"BARAO POLVORA","RAINHA GLACIAL","MESTRE GIRO","MAESTRO FOLE","FLAMA","ASTRAL","DONA NEVOA","CAVALEIRO DE OURO","CAPITAO CORAL","REI DA MASCARA"')
extend('colors','0xD93839,0x46AEF4,0x27AC78,0x9A4CEE,0xF46827,0x454CB5,0xD653A4,0xBD843A,0x17A0AD,0xAE2944')
extend('bossHints','"NA PAUSA ATIRE DE LONGE","NA PAUSA SALTE E ATIRE DE PERTO","NA PAUSA ALTERNE NORMAL E BAIXO","NA PAUSA ATIRE NA DESCIDA DE LONGE","NA PAUSA CORRA E ATIRE DE PERTO","NA PAUSA ATIRE NO ALTO AO DESCER","NA PAUSA ATIRE PERTO DO CHAO","NA PAUSA CORRA E ATIRE DE LONGE","NA PAUSA ATIRE DE PERTO EM PE","NA PAUSA ALTERNE BAIXO E ALTO"')
for a in ['portals','trophies','bossTex','levelTex','bossImages']:sub(a+'[10]',a+'[20]')
sub('HUB_LIMIT=2650','HUB_LIMIT=4680')
sub('for(int j=0;j<6;j++)hubCoins','for(int j=0;j<10;j++)portals[10+j]={float((j<5?-1:1)*(1990+615*(j%5))),float(145+(j%2)*92)};for(int j=0;j<6;j++)hubCoins')
for line in s.splitlines():
 if 'portals[' in line and '<10;' in line and 'initHub()' not in line and 'portals[10+j]' not in line:sub(line,line.replace('<10;','<20;'))
sub('heights[lev][i%5]','heights[lev%10][(i+lev/10*2)%5]')
sub('g.level==9?(g.bossCycle%3==0?6:g.bossCycle%3==1?7:0):g.level;', '''g.level==9?(g.bossCycle%3==0?6:g.bossCycle%3==1?7:0):g.level;
 if(g.level>=10){const int combos[10][3]={{0,2,0},{1,5,1},{3,7,4},{8,1,0},{2,4,3},{5,6,8},{6,0,4},{7,3,7},{8,4,2},{6,5,7}};style=combos[g.level-10][g.bossCycle%3];}''')
sub('5.8f+g.level*.30f','5.8f+(g.level%10)*.30f')
sub('case 9:return s.kind==(g.bossCombo%3);','''case 9:return s.kind==(g.bossCombo%3);
 case 10:return dist>190;
 case 11:return dist<220&&s.kind==1;
 case 12:return s.kind==(g.bossCombo%2?2:0);
 case 13:return s.kind==4&&dist>130;
 case 14:return s.kind==3&&dist<235;
 case 15:return s.kind==4&&s.y<g.bossY-80;
 case 16:return s.kind==2&&dist<190;
 case 17:return s.kind==3&&dist>160;
 case 18:return s.kind==0&&dist<170;
 case 19:return s.kind==(g.bossCombo%2?1:2);''')
sub('4+lev/3','4+lev/4')
sub('4+g.level/3','4+g.level/4')
sub('n*58,130,51','n*54,130,47')
sub('g.level==9?(g.bossCombo','g.level==19?(g.bossCombo%2?"AGORA SALTE E ATIRE":"AGORA AGACHE E ATIRE"):g.level==12?(g.bossCombo%2?"AGORA AGACHE E ATIRE":"AGORA ATIRE EM PE"):g.level==9?(g.bossCombo')
sub('g.level+1:0,effect','g.level%10+1:0,effect')
sub('help[g.level]', 'help[g.level%10]')
sub('if(g.level==1||g.level==9)p.x', 'if(g.level>=10){p.x+=int(54*std::sin(g.tick*.021f+n+g.level));p.y+=int((12+g.level)*std::cos(g.tick*.034f+n));}if(g.level==1||g.level==9)p.x')
for a in ['g.level==5&&i.jump','g.level==4?-21.f','g.level==7?2.20f','g.level==0?91','g.level==6)&&!g.grab','g.level==6){g.px','g.level==3?-16','g.level==8?58','doubleJump(g.level)']:
 sub(a,a.replace('g.level','g.level%10'))
sub('"%d/10",g.completed','"%d/20",g.completed')
sub('if(id>=0&&id<10)','if(id>=0&&id<20)')
sub('if(id>=12&&id<15)enterFair(g,id-12);if(id==10)','if(id>=22&&id<25)enterFair(g,id-22);if(id==20)')
sub('if(id==11){g.hz','if(id==25||id==26){g.hx=g.camera=id==25?-3150:3150;g.hz=g.cameraZ=485;}if(id==21){g.hz')
sub('i<10;i++)if(g.trophies','i<20;i++)if(g.trophies')
sub('i<10;i++)if(mask','i<20;i++)if(mask')
sub('performers[8],beasts','performers[10],beasts')
sub('},94,a.face','},139,a.face')
sub('},94,1,std::sin','},139,1,std::sin')
sub('y+100+std::sin','y+152+std::sin')
sub('(j-1)*51','(j-1)*80')
sub('float h=58+n%5*5.f','float h=139')
sub('V hip={x,h*.36f+bob,z};','''if(performers[8].p){billboard(performers[8+n%2],{x,bob,z},139,v.mode==1?-1:1,swing*3);return;}V hip={x,h*.36f+bob,z};''')
sub('if(outside({x,40,z},52))','if(outside({x,65,z},100))')
sub('x=-2800;x<2800','x=-4900;x<4900')
sub('x=-2600;x<2700','x=-4700;x<4800')
sub('x=-2700;x<2800','x=-4700;x<4800')
sub('x=-2400;x<2600','x=-4800;x<4900')
sub('(x+2400)/600%10','(x+4800)/600%10')
sub('if(g.mode==1)phaseDraw','if(g.mode==1)phaseDraw')
sub('wheel(1090,-490,g.tick);','''for(int side=-1;side<=1;side+=2){
 float m=side*3150.f;
 wheel(m,-410,g.tick);carousel(m+side*645,-160,g.tick);
 tent3(m-side*680,-310,247,130,192,side<0?0x276DBD:0xBE3868,g.tick);
 tent3(m+side*1240,-320,230,130,197,side<0?0x308B77:0xA6334D,g.tick);
 for(int j=0;j<10;j++){
 float x=side*(1760+j*302.f),z=460+65*std::sin(g.tick*.013f+j);
 if(!visible(x))continue;
 if(performers[8].p)billboard(performers[j],{x,2,z},139,side,std::sin(g.tick*.07f+j)*3);
 disc({x,1,z},24,10,0x74545B);
 }
 if(visible(m,850))for(int j=0;j<36;j++){
 auto rail=[&](int i){return V{m-850+48*i,200+86*std::sin(i*.34f)+45*std::cos(i*.57f),-180};};
 V q=rail(j),e=rail(j+1);tube(q,e,5,5,0xFFCD75,6,true);
 if(j%3==0)tube({q.x,0,q.z},q,5,3,0x8D4453,5);
 if(j==int(g.tick/6)%36){float t=(g.tick%6)/6.f;cub({q.x+t*48,q.y+(e.y-q.y)*t,q.z},55,24,27,0xEC3461);}}
 }
 wheel(1090,-490,g.tick);''')
line=next(l for l in s.splitlines() if 'Spot p=portals[n];if(!visible' in l)
sub(line,''' for(int n=0;n<20;n++){Spot p=portals[n];float x=p.x,z=p.z;if(outside({x,98,z},160))continue;
 unsigned c=g.trophies[n]?0x4BD79C:colors[n];tube({x,0,z},{x,6,z},71,69,0xCE9251,18);
 disc({x,7,z},62,59,c,18);
 for(int k=-1;k<=1;k+=2){cub({x+k*55,0,z},15,116,20,c);cub({x+k*55,0,z},26,14,25,0xF9BB61);
 for(int j=0;j<5;j++)ball({x+k*55,24.f+j*20,z+12},4,4,4,0xFFD073,5,true);}
 for(int k=0;k<14;k++){float a=k*PI/14,b=a+PI/14;V A={x+55*std::cos(a),116+55*std::sin(a),z},B={x+55*std::cos(b),116+55*std::sin(b),z};tube(A,B,10,10,c,6);A.z+=11;ball(A,4,4,4,0xFFEC99,5,true);}
 for(int k=-3;k<=3;k++)cub({x+k*19,179,z},19,12,35,k%2?c:0xFFF3CF);
 ball({x,186,z},12,12,12,0xFFE080,7,true);}''')
sub('portals[i].x,91,portals[i].z','portals[i].x,188,portals[i].z')
sub('portals[i].x)<160','portals[i].x)<470')
sub('int w=int(std::strlen(names[i]))*6+14;panel(r,x-w/2,y,w,17);center(r,x,y+3,names[i],1,0xFFE4A7);','char title[42];std::snprintf(title,sizeof(title),"%02d  %s",i+1,names[i]);int w=int(std::strlen(title))*12+26;panel(r,x-w/2,y,w,34);center(r,x,y+7,title,2,0xFFE4A7);')
sub('g.hz>765?"ZOO DO CIRCO"', 'g.hx<-1650?"PARQUE LUNAR":g.hx>1650?"PARQUE REAL":g.hz>765?"ZOO DO CIRCO"')
sub('static Img chars[3]', 'static Img chars[3]')
sub('int ix=clampi(int(u*(im->w-1)+.5f),0,im->w-1),iy=clampi(int(v*(im->h-1)+.5f),0,im->h-1);unsigned src=im->p[iy*im->w+ix];if((src>>24)<100)continue;col=src&0xffffff;', '''float fx=clampf(u*(im->w-1),0,im->w-1),fy=clampf(v*(im->h-1),0,im->h-1);
 int ix=int(fx),iy=int(fy),dx=ix+1<im->w,dy=(iy+1<im->h)?im->w:0;
 const unsigned* a=im->p+iy*im->w+ix;
 auto blend=[](unsigned c,unsigned d,unsigned t){return ((((c&0xff00ff)*(256-t)+(d&0xff00ff)*t)>>8)&0xff00ff)|((((c>>8&0xff00ff)*(256-t)+(d>>8&0xff00ff)*t))&0xff00ff00);};
 int tx=int((fx-ix)*256),ty=int((fy-iy)*256);
 unsigned src=blend(blend(a[0],a[dx],tx),blend(a[dy],a[dy+dx],tx),ty);
 unsigned alpha=src>>24;if(alpha<32)continue;col=(alpha>=250?src:blend(frame[id],src,alpha))&0xffffff;''')
sub('static State g;\nextern "C" {','''static State g;
static unsigned pixels[1024*768];
static PackedImage custom[10];
extern "C" {
EMSCRIPTEN_KEEPALIVE unsigned* artData(){return pixels;}
EMSCRIPTEN_KEEPALIVE int art(int id,int w,int h){
 if(w<2||h<2||w>1024||h>768||id<0||id>=30)return 0;
 for(int j=0;j<w*h;j++){unsigned a=pixels[j];pixels[j]=(a&0xff00ff00)|((a&255)<<16)|((a>>16)&255);}
 if(id<10){
 auto& im=park3d::performers[id];im.w=w;im.h=h;im.p=(unsigned*)std::malloc(w*h*4);
 if(!im.p)return 0;std::memcpy(im.p,pixels,w*h*4);return 1;
 }
 SDL_Texture*t=SDL_CreateTexture(r,SDL_PIXELFORMAT_ARGB8888,SDL_TEXTUREACCESS_STATIC,w,h);
 if(!t||SDL_UpdateTexture(t,nullptr,pixels,w*4)<0)return 0;
 SDL_SetTextureBlendMode(t,SDL_BLENDMODE_BLEND);
 if(id<20){bossTex[id]=t;custom[id-10]={w,h,nullptr,nullptr};bossImages[id]=&custom[id-10];}
 else levelTex[id-10]=t;
 return 1;
}
''')
sub('int style=g.level==9?', 'int style=g.level==9?')
sub('n<10;n++){State portal','n<20;n++){State portal') if 'n<10;n++){State portal' in s else None
sub('g.level==1||g.level==5||g.level==9)for(int a=', 'g.level%10==1||g.level%10==5||g.level%10==9)for(int a=')
sub('if(g.level==4){line(r,x,y,x+p.w','if(g.level%10==4){line(r,x,y,x+p.w')
sub('else if(g.level==8){line(r,x+p.w','else if(g.level%10==8){line(r,x+p.w')
sub('if(g.level==2){ellipse(r,x+p.w','if(g.level%10==2){ellipse(r,x+p.w')
sub('case 15:return g.timer;','case 15:return g.timer;case 16:return g.bossHp;case 17:return g.fair;')
sub('for(int l=0;l<10;l++){','for(int l=0;l<20;l++){')
sub('g.completed!=10','g.completed!=20')
sub('g.bossCombo%3:0;g.shots[0]', '''g.bossCombo%3:0;if(l>=10){int types[]={0,1,g.bossCombo%2?2:0,4,3,4,2,3,0,g.bossCombo%2?1:2};kind=types[l-10];}g.shots[0]''')
sub('l==1||l==5)?110','l==1||l==5||l==15)?110')
sub('kind,g.bossX-180','kind,g.bossX-(l==18?125:l==10?210:180)')
sub('ten boss attack cycles','twenty boss attack cycles')
sub('CROWD=36','CROWD=18')
sub('n/3%4-2','n/3%3-1')
sub('(n/12)*52','(n/9)*80')
sub(')*62.f,h.z+75',')*99.f,h.z+98')
sub(')*62;v.tz=show.z+75',')*99;v.tz=show.z+98')
sub('billboard(performers[8+n%2]', 'billboard(performers[(n*7+8)%10]')
sub('park3d::labelPos(f.x,104,f.z,x,y)','park3d::labelPos(f.x,141,f.z,x,y)')
sub('static Img dusk;', 'static Img dusk,parks[4];')
sub('else levelTex[id-10]=t;', '''else{
 levelTex[id-10]=t;
 if(id==21||id==22||id==25||id==27){
 auto& im=park3d::parks[id==21?0:id==22?1:id==25?2:3];im.w=w;im.h=h;
 im.p=(unsigned*)std::malloc(w*h*4);if(!im.p)return 0;std::memcpy(im.p,pixels,w*h*4);
 }
}''')
sub('float m=side*3150.f;', '''float m=side*3150.f;
 for(int k=0;k<3;k++){
 float x=side*(2110.f+1550*k),z=-620;
 Img* art=&parks[side<0?(k==1?2:0):(k==1?3:1)];
 if(art->p&&visible(x,1300)){
 Q a=camera({x-775,700,z},0,0),b=camera({x+775,700,z},1,0),c=camera({x+775,-6,z},1,1),d=camera({x-775,-6,z},0,1);
 triangle(a,b,c,0,art);triangle(a,c,d,0,art);}
 }
 for(int k=0;k<14;k++){
 float x=side*(1710.f+224*k),z=560;
 if(outside({x,32,z},92))continue;
 disc({x,2,z},75,29,0xE8A357,20);disc({x,3,z},70,25,0x266641,20);
 for(int j=0;j<9;j++){
 float a=x-48+j*12,b=z+12*std::sin(j*1.9f);
 ball({a,12,b},15,12,13,0x347148,6);ball({a,23,b},7,6,7,j%3==0?0xFF4A68:j%3==1?0xFFDE63:0xFABDD8,6,true);
 }
 }''')
sub('id==25?-3150:3150','id==25?-3220:3220')
sub('float x=side*(1760+j*302.f),z=460','float x=side*(1760+j*302.f),z=370')
sub('int w=int(std::strlen(titles[j]))*12+44;', 'int w=int(std::strlen(titles[j]))*12+44;if(std::abs(x-640)<w/2+55&&y>220)y=194;')
sub('float x=p.x+(j-1)*80','float x=p.x+(j-1)*90')
sub('if(g.level==1||g.level==5){line','if(g.level%10==1||g.level%10==5){line')
sub('if(g.level==2||g.level==4){line','if(g.level%10==2||g.level%10==4){line')
sub('g.level==8){ellipse(r,x,y,23','g.level%10==8){ellipse(r,x,y,23')
# Edition 15. Textures come from the offline web bundle.
def section(a,b,replacement):
 global s
 i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+replacement+s[j:]
sub('static SDL_Texture* levelTex[20]', 'static SDL_Texture* props[16]={};static SDL_Texture* scenery[21]={};static SDL_Texture* levelTex[20]')
sub('id>=30)return 0;', 'id>=67)return 0;')
sub('if(id<20){bossTex[id]', 'if(id>=46){scenery[id-46]=t;return 1;}if(id>=30){props[id-30]=t;return 1;}if(id<20){bossTex[id]')
sub('int state=IDLE;', 'float flight=0,breath=0;int state=IDLE;')
sub('a.phase+=.09f+.53f*a.weight;', '''a.breath+=.047f;if(a.breath>2*PI)a.breath-=2*PI;
 a.flight+=(clampf(vertical/16.f,-1,1)-a.flight)*.18f;
 a.phase+=(ground?.025f+speed*.044f:.045f);''')
sub('a.squash*=.77f','a.squash*=.80f')
section(' float phase=std::sin(a.phase);int split=', '\n}', ''' float cycle=std::sin(a.phase),contact=std::cos(a.phase);
 float stride=a.weight*(1-a.air)*(1-.78f*a.low),floating=a.air;
 int split=134,top=h*split/220,leg=h-top,half=w/2;
 int bob=int(std::round(3.3f*stride*cycle*cycle+1.2f*std::sin(a.breath)*(1-stride)+2*floating));
 int hip=feet-int(leg*(1-.45f*a.low-.125f*a.squash))-bob;
 int dir=face==1?1:face==-1?-1:0;
 for(int k=0;k<2;k++){
 int j=face==1?1-k:k;float side=k?1.f:-1.f;
 float angle=side*(cycle*stride*23+floating*(12-6*a.flight)+6*a.low);
 float bend=std::fmax(0.f,-side*contact*dir)*stride*10+floating*(side*dir>0?9:4);
 int length=int((feet-hip-bend)/std::fmax(.85f,std::cos(angle*PI/180)));
 SDL_Rect cut={40*j,split,40,220-split},d={x-w/2+k*half,hip-2,half+1,length+2};
 SDL_Point pivot={half/2,2};SDL_RenderCopyEx(r,tex[t],&cut,&d,angle,&pivot,flip);
 }
 int torso=int(top*(1-.12f*a.low-.045f*a.squash));
 SDL_Rect src={0,0,80,split+4},dst={x-w/2,hip-torso,w,torso+4};
 SDL_Point pivot={w/2,torso};float tilt=dir*(5*a.lean+12*a.low-4*a.flight*floating+cycle*stride);
 SDL_RenderCopyEx(r,tex[t],&src,&dst,tilt,&pivot,flip);''')
sub('float hx=0,hz=460','float follow=0;int impact=0;float hx=0,hz=460')
sub('g.level=lev;g.extra=true;', 'g.level=lev;g.follow=0;g.impact=0;g.extra=true;')
sub('g.vy=-7.f;', 'g.vy+=( -7.f-g.vy)*.46f;')
sub('g.grounded?.38f:.24f','g.grounded?.32f:.22f')
sub('static void update(State&g,const Input&i){', '''struct Trap {int kind,x,y;float rot;};
static Trap trap(const State&g,int n){
 int kind=(n+g.level*3+g.level/5)%4;
 const int X[]={422,1350,2130,2890,3790,4710,5510,6970,7580,8240};
 int x=X[n]+(n==0?0:((g.level*47+n*23)%121)-60);
 float t=g.tick*.037f+n*2.7f;
 if(kind==0)return {0,x+int(64*std::sin(t)),FLOOR-31,110*std::sin(t)};
 if(kind==1)return {1,x+int(85*std::sin(t)),FLOOR-136+int(19*std::cos(2*t)),24*std::sin(t)};
 if(kind==2)return {2,x,FLOOR-34-int(75*(1+std::cos(t))),float(g.tick*4%360)};
 return {3,x,FLOOR-39,0};
}
static void traps(State&g){
 if(g.impact)g.impact--;
 for(int n=0;n<10;n++){
 Trap q=trap(g,n);if(std::abs(g.px-q.x)>46)continue;
 float top=g.py-(g.crouch?90:133);
 if(g.py>q.y-24&&top<q.y+24&&!g.inv){damage(g);g.impact=20;}
 }
 float desired=clampf(g.px-394+g.vx*5,0,END-W+135);
 g.follow=std::fabs(g.follow-desired)>550?desired:g.follow+(desired-g.follow)*.16f;
}
static void update(State&g,const Input&i){''')
sub('animate(g.anim,std::fabs(g.vx),','traps(g);animate(g.anim,std::fabs(g.vx),')
sub('static void enemyDraw(','''static void prop(SDL_Renderer*r,int id,int x,int y,int w,int h,double tilt=0,bool flip=false){
 if(!props[id]||x+w/2<0||x-w/2>W)return;
 SDL_Rect d={x-w/2,y-h/2,w,h};SDL_RenderCopyEx(r,props[id],nullptr,&d,tilt,nullptr,flip?SDL_FLIP_HORIZONTAL:SDL_FLIP_NONE);
}
static void obstacleDraw(SDL_Renderer*r,const State&g,int cam){
 for(int n=0;n<10;n++){
 Trap q=trap(g,n);int x=q.x-cam;if(x< -85||x>W+85)continue;
 int ids[]={7,6,12,13};
 if(q.kind==1){int pole=x-int(85*std::sin(g.tick*.037f+n*2.7f));
 for(int k=-2;k<3;k++)line(r,pole+k,0,x+k,q.y,k==1?0xF6D19C:0x6A4333);}
 shadow(r,x,FLOOR,32,6);
 if(q.kind==3)softEllipse(r,x,q.y,58,59,0xFF721E,95);
 prop(r,ids[q.kind],x,q.y,q.kind==3?76:65,q.kind==3?82:65,q.rot);
 if(std::fabs(g.px-q.x)<235&&q.x>g.px-35&&g.py>=FLOOR-5){
 const char* msg=q.kind==1?"AGACHE":q.kind==2&&q.y<FLOOR-135?"PASSE":"PULE";
 panel(r,x-51,q.y-83,102,32);center(r,x,q.y-77,msg,2,0xFFDF90);}
 }}
static void enemyDraw(''')
section(' if(type==0){ellipse(r,x,y-23','\n}', ''' float t=g.tick*.126f+n,pace=e.mode==CHASE?1.5f:1.f;
 int bounce=int(std::fabs(std::sin(t*pace))*(type==0?16:5));
 int h=(type==3?111:type==1?99:84)-(e.mode==WINDUP?12:0);
 int w=type==3?88:type==2?105:91;
 prop(r,type,x,y-bounce-h/2,w,h,e.mode==WINDUP?-e.dir*12:std::sin(t)*4,e.dir>0);
 if(e.mode==WINDUP||e.mode==STRIKE)tri(r,x-8,y-h-35,x+8,y-h-35,x,y-h-21,0xFFCB54);''')
section(' int cam=clampi(int(g.px)-390',' for(int j=0;j<40;j++){',''' int cam=int(g.follow+.5f);unsigned c=colors[g.level];
 SDL_Rect panorama={-cam/36,0,W+240,720};
 int scene=g.level==19&&g.puzzle==3&&g.px>ARENA-620?20:g.level;
 SDL_RenderCopyEx(r,scenery[scene]?scenery[scene]:levelTex[g.level],nullptr,&panorama,0,nullptr,SDL_FLIP_NONE);
 alphaBox(r,0,0,W,FLOOR,0x271039,g.level<5?17:33);
 int deck=g.level<5?8:g.level<10?9:g.level<15?10:11;
 for(int i=0;i<8;i++){int x=i*218-cam%218;prop(r,deck,x,FLOOR+60,244,130);}
 for(int n=0;n<5;n++){int x=n*374-(cam/2)%374+28,y=60+int(30*std::sin(g.tick*.021f+n));
 line(r,x,0,x,y,0x4B3248);prop(r,15,x,y+30,54,78,std::sin(n+g.tick*.012f)*6);}
 ''')
section(' for(int n=0;n<9;n++){int x=n*195-', ' for(int n=0;n<PC;n++){Platform p=platforms[n];if(p.x+p.w>=cam','')
sub('platformDraw(r,x,y,p.w,c);','prop(r,deck,x+p.w/2,y+22,p.w+14,55);')
section(' for(int n=0;n<3;n++){int x=1060+n*2460+g.level*9-cam;', ' for(int n=0;n<3;n++){int x=puzzleX(n)-cam;', ''' for(int n=0;n<3;n++){int x=1060+n*2460+g.level*9-cam;prop(r,14,x,FLOOR-25,78,60);}
 obstacleDraw(r,g,cam);
 for(int n=0;n<SC;n++)if(!g.stageTaken[n]&&coinX[n]>cam-30&&coinX[n]<cam+W+30){
 int x=coinX[n]-cam,y=coinY[n]-int(std::sin(g.tick*.06f+n)*5);
 softEllipse(r,x,y,25,25,0xFFBC33,66);prop(r,5,x,y,38,38,std::sin(g.tick*.05f+n)*9);}
 ''')
sub('int x=int(g.px)-cam;shadow(r,x,FLOOR,24,6);','int x=int(g.px)-cam;shadow(r,x,g.grounded?int(g.py):FLOOR,26,6);if(g.impact)alphaBox(r,0,0,W,H,0xD42C35,g.impact*3);')
# Each leg needs a full shoe in profile. Keep the original image intact at rest.
sub('int split=134,top=h*split','int split=t==1?144:134,top=h*split')
sub('for(int k=0;k<2;k++){\n int j=face==1?1-k:k;', '''for(int k=0;k<2;k++){
 if(t==1&&!k&&stride+.9f*floating<.045f)continue;
 int j=face==1?1-k:k;''')
sub('SDL_Point pivot={half/2,2};SDL_RenderCopyEx', '''if(t==1){
 cut={0,split,80,220-split};d.x=x-w/2;d.w=w;
 if(!k){d.x-=int(4*stride)*dir;d.y-=2;d.h-=1;}
 }
 SDL_Point pivot={d.w/2,2};SDL_RenderCopyEx''')
sub('FLOOR-136+int(19*std::cos(2*t))','FLOOR-141+int(9*std::cos(2*t))')
sub('q.y<FLOOR-135','q.y<FLOOR-164')
sub('alphaBox(r,0,0,W,FLOOR,0x271039,g.level<5?17:33);','''alphaBox(r,0,0,W,FLOOR,0x271039,g.level<5?14:28);
 if(g.level>=5&&g.level<10){
  alphaBox(r,0,0,W,FLOOR,c,36);
  for(int j=0;j<4;j++){
   int x=280+j*448-(cam/3)%448,y=189+int(34*std::sin(g.tick*.023f+j));
   for(int a=-1;a<=1;a++)line(r,x+a,0,x+a,y,0xA47840);
   prop(r,15,x,y,52,71,std::sin(j+g.tick*.022f)*9);}
 }''')
sub('int deck=g.level<5?8:g.level<10?9:g.level<15?10:11;', 'int deck=g.level<5?8:g.level<10?9:g.level<15?(g.level==11||g.level==14?10:11):g.level==16?8:11;')
sub('LUZES %d/3   MOEDAS %d/40','LUZES %d/3   ESTRELAS %d/40')
# New obstacle schedule, with a clear approach to switches and spring pads.
section(' int kind=(n+g.level*3+g.level/5)%4;', 'static void traps(State&g)', ''' static const int X[]={408,865,1430,1980,2360,2780,3180,3870,4440,4890,5330,5650,6480,6890,7370,7760,8240};
 int kind=n==0?g.level%4:(n+g.level*5+g.level/3)%7;
 int x=X[n]+(n?((g.level*37+n*11)%61)-30:0);
 float t=g.tick*(.031f+.001f*(g.level%8))+n*2.7f;
 if(kind==0)return {0,x+int(62*std::sin(t)),FLOOR-31,114*std::sin(t)};
 if(kind==1)return {1,x+int(80*std::sin(t)),FLOOR-141+int(8*std::cos(2*t)),24*std::sin(t)};
 if(kind==2)return {2,x,FLOOR-34-int(76*(1+std::cos(t))),float(g.tick*4%360)};
 if(kind==4)return {4,x,FLOOR-int(52+148*std::fmax(0.f,std::sin(t))),0};
 if(kind==5)return {5,x+int(98*std::cos(t)),FLOOR-154+int(16*std::sin(t)),float(g.tick*5%360)};
 if(kind==6)return {6,x+int(62*std::sin(t)),FLOOR-28-int(140*std::fabs(std::sin(t*.68f))),float(g.tick*3%360)};
 return {3,x,FLOOR-39,0};
}
''')
sub('n<10;n++){\n Trap','n<17;n++){\n Trap')
sub('int ids[]={7,6,12,13};','int ids[]={7,6,12,13,6,12,7};')
sub('int pole=x-int(85*std::sin(g.tick*.037f+n*2.7f))','int pole=x-int(80*std::sin(g.tick*(.031f+.001f*(g.level%8))+n*2.7f))')
sub('shadow(r,x,FLOOR,32,6);','''if(q.kind==4){
 for(int j=-3;j<=3;j++)line(r,x+j,0,x+j,q.y,j==2?0xFFD58C:0x572C31);
 box(r,x-42,FLOOR-5,84,5,q.y>FLOOR-140?0xF34A42:0x7CECC2);}
 if(q.kind==5){line(r,x-110,FLOOR-154,x+110,FLOOR-154,0xF7B64F);}
 shadow(r,x,FLOOR,32,6);''')
sub('q.kind==1?"AGACHE":q.kind==2&&q.y<FLOOR-164?"PASSE":"PULE"', '(q.kind==1||q.kind==5)?"AGACHE":q.kind==4?(q.y<FLOOR-158?"PASSE":"ESPERE"):(q.kind==2||q.kind==6)&&q.y<FLOOR-162?"PASSE":"PULE"')
sub('int split=t==1?144:134','int split=t==1?144:134')
section(' for(int k=0;k<2;k++){\n if(t==1&&!k', ' int torso=int(top', ''' for(int k=0;k<2;k++){
 int j=face==1?1-k:k;
 float side=k?1.f:-1.f,drive=cycle*side;
 float swing=std::fmax(0.f,-side*contact*dir)*stride;
 int width=t==1?w:half+1,root=x+(t==1?0:(k?half/2:-half/2));
 if(t==1&&k==0&&stride+floating<.04f)continue;
 int sx=t==1?0:j*40,sw=t==1?80:40;
 int mid=split+(220-split)*48/100;
 float reach=-drive*stride*leg*.40f+dir*floating*side*leg*.32f;
 float rise=leg*(swing*.34f+floating*(side*dir>0?.34f:.13f));
 float knee=dir*(swing*leg*.23f+floating*leg*.16f+.24f*leg*a.low);
 int toe=root+int(reach),ankle=feet-int(rise);
 int joint=root+int(reach*.46f+knee),jy=int(hip+(ankle-hip)*.48f);
 auto segment=[&](int u,int v,int ax,int ay,int bx,int by){
  float dx=bx-ax,dy=by-ay,angle=-std::atan2(dx,dy)*180/PI;
  SDL_Rect cut={sx,u,sw,v-u},d={ax-width/2,ay-2,width,int(std::sqrt(dx*dx+dy*dy))+3};
  SDL_Point pivot={width/2,2};SDL_RenderCopyEx(r,tex[t],&cut,&d,angle,&pivot,flip);
 };
 segment(mid-2,220,joint,jy,toe,ankle);
 segment(split,mid+1,root,hip,joint,jy);
 }
''')
sub('a.phase+=(ground?.025f+speed*.044f:.045f);','a.phase+=ground?(.018f+speed*.031f):.028f;')
sub('float follow=0;', 'int tickets=0,prize=0,flashTrip=0,ride=0,from=0,to=0;float follow=0;')
sub('static void update(State&g,const Input&i){','''static const Spot stops[4]={{0,735},{3290,735},{0,2030},{-3290,735}};
static const char* stopNames[]={"PRACA","PARQUE REAL","JARDIM DAS LUZES","PARQUE LUNAR"};
static const Spot passes[12]={{65,337},{-960,470},{963,633},{1910,785},{4080,418},{4120,1700},{1820,2150},{-735,1960},{-2450,2190},{-4260,1440},{-3710,330},{-2010,690}};
static int countPass(const State&g){int n=0;for(int i=0;i<12;i++)if(g.tickets&(1<<i))n++;return n;}
static int nextPass(const State&g){
 int k=-1;float best=99999;
 for(int j=0;j<12;j++)if(!(g.tickets&(1<<j))){
 float d=distance(g.hx-passes[j].x,g.hz-passes[j].z);if(d<best){k=j;best=d;}}
 return k;
}
static bool tour(State&g,bool action,bool cancel){
 if(g.flashTrip)g.flashTrip--;
 if(g.ride){
 if(cancel){g.ride=0;g.hx=g.camera=stops[g.from].x;g.hz=g.cameraZ=stops[g.from].z;return true;}
 float t=1- --g.ride/180.f;t=t*t*(3-2*t);
 Spot a=stops[g.from],b=stops[g.to];g.hx=g.camera=a.x+t*(b.x-a.x);
 g.hz=g.cameraZ=a.z+t*(b.z-a.z);g.yaw=0;g.anim=AnimPose();g.jumpZ=g.jumpV=0;
 return true;}
 int n=nearestSpot(g,stops,4,98);
 if(action&&n>=0){
 g.from=n;g.to=(n+1)%4;g.ride=180;g.hvx=g.hvz=0;g.talkNpc=-1;return true;}
 int q=nextPass(g);
 if(q>=0&&near(g.hx,g.hz,passes[q].x,passes[q].z,42)){g.tickets|=1<<q;g.flashTrip=104;g.coins+=10;}
 if(action&&near(g.hx,g.hz,0,2290,96)&&g.tickets==4095&&!g.prize){g.coins+=300;g.prize=1;g.flashTrip=180;return true;}
 return false;
}
static void update(State&g,const Input&i){''')
sub('if(g.stampTimer)g.stampTimer--;','if(tour(g,act,back))return;if(g.stampTimer)g.stampTimer--;')
sub('45,1590);','45,2430);')
sub('1545*(h-52)','2385*(h-52)')
sub('int X=mx(g.hx),Y=mz(g.hz);','''for(int j=0;j<4;j++){Spot p=stops[j];box(r,mx(p.x)-3,mz(p.z)-3,7,7,0x73E2FC);}
 for(int j=0;j<12;j++)if(!(g.tickets&(1<<j)))star(r,mx(passes[j].x),mz(passes[j].z),5,0xFFE562);
 int X=mx(g.hx),Y=mz(g.hz);''')
sub('g.hx<-1650?"PARQUE LUNAR"', 'g.hz>1750?"JARDIM DAS LUZES":g.hx<-1650?"PARQUE LUNAR"')
sub('wz>=1280&&wz<1600','wz>=1280&&wz<1600)||(wz>=1880&&wz<2360')
sub('static void hubReturn(State&g){','static void hubReturn(State&g){g.ride=0;g.flashTrip=0;')
sub('if(id==25||id==26)', 'if(id==27){g.hx=g.camera=0;g.hz=g.cameraZ=2160;}if(id==25||id==26)')
sub('case 17:return g.fair;', 'case 17:return g.fair;case 18:return g.tickets;case 19:return g.prize;case 20:return g.ride;')
sub('EMSCRIPTEN_KEEPALIVE int medals()', '''EMSCRIPTEN_KEEPALIVE void passport(int mask,int prize,int coins){g.coins=clampi(coins,0,999999);g.tickets=mask&4095;g.prize=prize&&g.tickets==4095;}
EMSCRIPTEN_KEEPALIVE int medals()''')
sub('static Img dusk,parks[4];','static Img dusk,parks[4];')
sub('static Img chars[3]', 'static Img decor[12];static Img chars[3]')
sub('id>=67)return 0;', 'id>=79)return 0;')
sub('if(id<10){\n auto& im=park3d::performers[id];','if(id<10||id>=67){\n auto& im=id<10?park3d::performers[id]:park3d::decor[id-67];')
sub('static void tent3(','''static void item(int id,float x,float y,float z,float h,int facing=1,float tilt=0){
 if(!decor[id].p||outside({x,y+h*.5f,z},h))return;
 if(h>=85&&z>eye.z-265&&co>.7f&&std::fabs(eye.x-x)<h*.85f)return;
 billboard(decor[id],{x,y,z},h,facing,tilt);
}
// Skin a textured mesh at the hip, knee, ankle and shoulder. Pin the stance foot.
static void strideMesh(const Img&im,V pos,float height,int face,float phase,float amount,float air,float crouch,bool gesture=false,bool animal=false){
 if(!im.p||outside({pos.x,pos.y+height/2,pos.z},height*1.1f))return;
 float w=height*im.w/im.h,cy=std::sin(phase),cx=std::cos(phase);
 const int N=8,M=12;Q grid[M+1][N+1];
 for(int j=0;j<=M;j++)for(int i=0;i<=N;i++){
 float u=i/float(N),v=j/float(M),s=(u-.5f)*2,side=clampf(s*4,-1,1);
 float leg=clampf((v-(animal?.64f:.60f))/.4f,0,1);
 float knee=std::sin(PI*leg);
 float limbPhase=animal?std::sin(phase+u*9):cy*side;
 float lift=std::fmax(0.f,-cx*side)*amount*(1-air);
 float stride=limbPhase*amount*(1-air);
 float t=clampf((v-.28f)/.27f,0,1)*clampf((.68f-v)/.12f,0,1)*clampf((std::fabs(s)-.35f)*2,0,1);
 float dy=leg*(lift*.072f+air*(.075f+.034f*side))+(1-leg)*(.023f*cy*cy*amount-.16f*crouch+.005f*std::sin(phase*.48f));
 float dx=leg*(stride*.049f+side*air*.032f)+knee*(lift*.034f+.04f*crouch)*face+(1-v)*amount*.019f*face;
 if(!animal){dy+=t*(gesture?.054f*(1+cy):-.027f*stride);dx+=t*(gesture?-.047f*side*(1+cy):-.037f*stride);}
 float depthShift=height*(stride*leg*.105f-.055f*t*stride);
 Q q=camera({pos.x,pos.y+height*(1-v+dy),pos.z},face<0?1-u:u,v);
 q.x+=w*(u-.5f)+height*dx;q.d+=depthShift;grid[j][i]=q;
 }
 for(int j=0;j<M;j++)for(int i=0;i<N;i++){
 Q a=grid[j][i],b=grid[j][i+1],c=grid[j+1][i+1],d=grid[j+1][i];
 triangle(a,b,c,0,&im);triangle(a,c,d,0,&im);}
}
static void tent3(''')
sub('billboard(performers[(n*7+8)%10],{x,bob,z},139,v.mode==1?-1:1,swing*3);','strideMesh(performers[(n*7+8)%10],{x,0,z},139,v.tx<x?-1:1,tick*(walk?.136f:.095f)+n,walk?.85f:0,0,0,!walk);')
sub('billboard(performers[n],{a.x,a.walking?std::fabs(std::sin(g.tick*.32f+n))*3:0,a.z},139,a.face,a.walking?std::sin(g.tick*.2f+n)*2:0);','strideMesh(performers[n],{a.x,0,a.z},139,a.face,g.tick*.129f+n,a.walking?.9f:0,0,0,!a.walking);')
sub('billboard(beasts[n],{a.x,bob,a.z},animalHeights[n]*1.03f,a.face,std::sin(a.phase)*1.5f);','strideMesh(beasts[n],{a.x,bob,a.z},animalHeights[n]*1.03f,a.face,a.phase,a.mode==0?.68f:0,0,0,false,true);')
sub('billboard(performers[id],{x,y,p.z-44},139,1,std::sin(g.tick*.08f+j)*3);','strideMesh(performers[id],{x,y,p.z-44},139,1,g.tick*.105f+j,.32f,j==1?.25f:0,0,true);')
sub('billboard(performers[j],{x,2,z},139,side,std::sin(g.tick*.07f+j)*3);','strideMesh(performers[j],{x,2,z},139,side,g.tick*.11f+j,.7f,0,0);')
section(' playerLayer=true;for(int k=0;', ' playerLayer=false;', ''' playerLayer=true;
 if(!g.ride)strideMesh(im,{g.hx,g.jumpZ,g.hz},h,g.facing==1?-1:1,g.anim.phase,g.anim.weight,g.anim.air,low+g.anim.squash*.27f);
 else{
 billboard(decor[4],{g.hx,0,g.hz},143,stops[g.to].x>stops[g.from].x?-1:1);
 for(int j=0;j<4;j++){float a=((g.tick+12*j)%48)/48.f;
 ball({g.hx-54+65*a,138+a*76,g.hz},7+12*a,7+12*a,7+12*a,0xFFF2D2,6,true);}
 }
''')
sub('if(!visible(x))return;cub({x,0,z},22,9,22','if(!visible(x))return;if(decor[1].p){item(1,x,0,z,126);return;}cub({x,0,z},22,9,22')
sub('static void tree(float x,float z,int n){if(!visible(x))return;','static void tree(float x,float z,int n){if(!visible(x))return;if(decor[7].p){item(7,x,0,z,164+(n&1)*35);return;}')
sub('static void stall3(float x,float z,int n){','static void stall3(float x,float z,int n){if(decor[2].p){item(2+n%2,x,0,z,156);return;}')
section(' tube({x,0,z},{x,10,z},74',' lamp(x-k*68,z+27);',''' disc({x,1,z},63,29,0x865C56,20);item(0,x,0,z,86);
''')
section(' disc({x,2,z},75,29',' if(visible(m,850))', ''' item(0,x,0,z,84);}
''')
sub('tree(x,1720,(x/190)&1);','if(x%3==0)tree(x,1720,(x/190)&1);')
sub('Img* art=&parks[side<0?(k==1?2:0):(k==1?3:1)];','Img* art=&decor[k==1?(side<0?10:11):8];')
sub('ground(g);skyline();vista();plaza(g);','''ground(g);skyline();vista();plaza(g);
 for(int n=-3;n<=3;n++){
  float x=n*1690.f;
  Img& im=decor[n==0?9:n<0?10:11];
  if(!im.p||!visible(x,970))continue;
  auto panorama=[&](float z,bool rev){
   Q a=camera({x-845,745,z},rev?1:0,0),b=camera({x+845,745,z},rev?0:1,0),c=camera({x+845,-10,z},rev?0:1,1),d=camera({x-845,-10,z},rev?1:0,1);
   triangle(a,b,c,0,&im);triangle(a,c,d,0,&im);};
  panorama(2790,true);
  if(n!=0)continue;
  if(g.hz>865)panorama(370,false);
 }
 for(int i=-10;i<=10;i++){
 float x=i*454.f;
 if(!visible(x))continue;
 if(i%2==0)tree(x+125,2520,i);
 lamp(x,1810);item(0,x+61,0,1810,86);
 if(i%3==0)balloons(x+60,2420,g.tick);
 if(i%2==0)bunting(x,1770,g.tick,colors[(i+10)%10]);
 }
 for(int n=0;n<4;n++){Spot p=stops[n];
 if(!visible(p.x))continue;
 disc({p.x,2,p.z},105,58,0x834044,24);disc({p.x,2.7f,p.z},98,52,0xE5B967,24);
 if(!g.ride)item(4,p.x,4,p.z-20,109);
 }
 for(int j=0;j<12;j++)if(!(g.tickets&(1<<j))){
 Spot p=passes[j];if(!visible(p.x))continue;
 disc({p.x,2,p.z},24,16,0xB3743C);float bob=6*std::sin(g.tick*.049f+j);
 item(6,p.x,33+bob,p.z,39,1,bob);
 halo({p.x,53+bob,p.z},36,0xFFCE60,.24f);}
 item(5,0,0,2290,112);
 for(int n=-3;n<=3;n++){
 float x=n*1100.f;if(!visible(x))continue;
 if(n)carousel(x,2470,g.tick);
 for(int k=0;k<4;k++)strideMesh(performers[(n+3+k)%10],{x+200+k*76.f,0,1960+52*std::sin(.02f*g.tick+k)},139,1,.12f*g.tick+k,.6f,0,0,true);}
''')
sub('minimap(r,g);panel(r,24,20','''minimap(r,g);
 int tgt=nextPass(g);Spot dest=tgt<0?Spot{0,2290}:passes[tgt];
 float dx=dest.x-g.hx,dz=dest.z-g.hz;
 int station=nearestSpot(g,stops,4,98);char tip[88];
 if(g.ride)std::snprintf(tip,sizeof(tip),"EXPRESSO   /   %s",stopNames[g.to]);
 else if(station>=0)std::snprintf(tip,sizeof(tip),"ACAO   /   TREM PARA %s",stopNames[(station+1)%4]);
 else if(g.flashTrip)std::snprintf(tip,sizeof(tip),g.prize?"TESOURO ABERTO   +300":"BILHETE DOURADO   +10");
 else if(tgt<0&&!g.prize&&distance(dx,dz)<96)std::snprintf(tip,sizeof(tip),"ACAO PARA ABRIR O BAU");
 else if(!g.prize)std::snprintf(tip,sizeof(tip),"%s  %02d/12    %d M",tgt<0?"BAU":"BILHETES",countPass(g),int(distance(dx,dz)/10));
 else std::snprintf(tip,sizeof(tip),"EXPLORADOR DO CIRCO");
 int ww=std::strlen(tip)*12+72;
 panel(r,W-22-ww,22,ww,45);txt(r,W-22-ww+12,34,tip,2,0xFFE6AD);
 if(!g.prize&&station<0&&!g.ride&&!g.flashTrip){
 float a=std::atan2(dz,dx)+g.yaw;float X=std::cos(a),Y=std::sin(a);
 tri(r,1232+15*X,45+15*Y,1232-9*X-9*Y,45-9*Y+9*X,1232-9*X+9*Y,45-9*Y-9*X,0x66FFCF);}
 panel(r,24,20''')
sub('ESTRELAS NO MAPA - MINIJOGOS     PORTAIS DOURADOS - FASES     USE ACAO','SIGA A SETA VERDE PARA COLETAR BILHETES     AZUL NO MAPA - TREM')
sub('static Img dusk,parks[4];','static Img dusk,parks[4];')
Path('game/browser.cpp').write_text(s)
