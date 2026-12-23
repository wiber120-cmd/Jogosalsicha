from pathlib import Path
p=Path('game/console.cpp')
s=p.read_text()
def sub(old,new):
 global s
 assert old in s,old
 s=s.replace(old,new)
def section(a,b,t):
 global s
 i=s.index(a);j=s.index(b,i)
 s=s[:i]+t+s[j:]
sub('PS4    1.20','PS4    1.21')
# Draw the same static backdrop, tint and panel once per booth visit.
sub('static void fairDraw(SDL_Renderer*r,const State&g){','''static void scenery18(SDL_Renderer*,int,int);
namespace fair21 {
 static unsigned cached[fast20::High][fast20::Wide];
 static int booth=-1;
 static void start(SDL_Renderer*r,int id){
  fast20::begin(r);
  if(fast20::active&&booth==id){std::memcpy(fast20::layer,cached,sizeof(cached));return;}
  if(fast20::active)scenery18(r,id==8?0:(1+id*3)%20,0);
  else backdrop(r,id==8?stageTex:levelTex[(1+id*3)%20]);
  if(id==8){alphaBox(r,0,0,W,H,0x25162E,115);panel(r,220,178,840,405);}
  else{alphaBox(r,0,0,W,H,0x120B28,155);panel(r,100,86,1080,530);}
  if(fast20::active){std::memcpy(cached,fast20::layer,sizeof(cached));booth=id;}
 }
}
static void fairContents(SDL_Renderer*r,const State&g){''')
section(' backdrop(r,levelTex[(1+g.fair*3)%20]);','unsigned c=neon[g.fair];',' ')
sub('struct Trap {','''static void fairDraw(SDL_Renderer*r,const State&g){
 fair21::start(r,g.fair);fairContents(r,g);fast20::finish(r);
}
struct Trap {''')
section('static void miniDraw(SDL_Renderer*r,const State&g){','center(r,640,208,"BARRACA DE ALVO"', 'static void miniDraw(SDL_Renderer*r,const State&g){fair21::start(r,8);')
sub('"VOLTAR - VOLTAR",2,0xE6DBF0);hud(r,g);','"TRIANGULO - SAIR",2,0xE6DBF0);hud(r,g);fast20::finish(r);')
sub('if(act&&!g.miniPaid){int pos=', 'if(act&&g.miniPaid){talk(g,5);return;}if(act&&!g.miniPaid){int pos=')
sub('"VITORIA! +30 MOEDAS":"TENTE OUTRA VEZ NA PRACA"', '"VITORIA! +30   ACAO REPETE":"ACAO PARA REPETIR"')
# The live world now shares the 60 Hz clock. Match load and skip redundant interpolation.
sub('if(!screenTex)screenTex=SDL_CreateTexture(r,SDL_PIXELFORMAT_ARGB8888,SDL_TEXTUREACCESS_STATIC,MAX_RW,MAX_RH);','''if(!screenTex){
 SDL_SetHint(SDL_HINT_RENDER_SCALE_QUALITY,"0");
 screenTex=SDL_CreateTexture(r,SDL_PIXELFORMAT_ARGB8888,SDL_TEXTUREACCESS_STREAMING,MAX_RW,MAX_RH);
 SDL_SetHint(SDL_HINT_RENDER_SCALE_QUALITY,"1");}''')
sub('SDL_RenderCopyEx(r,screenTex,&src,&dst,0,nullptr,SDL_FLIP_NONE)','SDL_RenderCopy(r,screenTex,&src,&dst)')
sub('ms>21','ms>15')
sub('ms<12?fastFrames','ms<9?fastFrames')
sub('acc+=60*clampi(int(current-last),0,g.mode==1?133:67);','acc+=60*clampi(int(current-last),0,133);')
sub('Uint32 last=SDL_GetTicks(),acc=1000;', 'Uint32 last=SDL_GetTicks(),acc=1000,deadline=last,carry=0;')
section(' Uint32 elapsed=SDL_GetTicks()-current;unsigned period=', '\n }\n if(joy)SDL_JoystickClose', ''' // Absolute 60 Hz pacing: subtract presentation time, including VSync.
 Uint32 now=SDL_GetTicks();
 carry+=paused?2000:1000;deadline+=carry/60;carry%=60;
 int wait=int(deadline-now);
 if(wait>0)SDL_Delay(wait);
 else if(wait< -4)deadline=now;''')
# Shots connecting in the arena always hurt. Original vulnerabilities double damage.
sub('int stagger=0;', 'int lastHit=0;int stagger=0;')
sub('if(g.bossMode!=3)return false;float dist=', 'float dist=')
sub('case 6:return g.bossTimer>30;', 'case 6:return g.bossMode==2&&g.bossTimer>24;')
sub('g.bossTimer=66;g.bossY=FLOOR;', 'g.bossTimer=96;g.bossY=FLOOR;')
sub('(opening?66:40)', '(opening?96:40)')
sub('g.inv=85;', 'g.inv=g.puzzle==3?110:85;')
sub('if(i.action&&!g.cool){fire(g.shots,g.px+g.stageFace*24,g.py-(g.crouch?24:53),13.f*g.stageFace,0,','''if(i.action&&!g.cool){
 bool arena=g.puzzle==3&&g.px>=ARENA;
 int dir=arena?sign(g.bossX-g.px):g.stageFace;
 if(arena)g.stageFace=dir;
 float sy=g.py-(g.crouch?24:53);
 float aim=arena?clampf((g.bossY-85-sy)*16.f/std::fmax(70.f,std::fabs(g.bossX-g.px)),-10.f,10.f):0;
 fire(g.shots,g.px+dir*24,sy,(arena?16.f:13.f)*dir,aim,''')
sub('Shot&s=g.shots[n];if(s.active){s.x+=s.v;', '''Shot&s=g.shots[n];if(s.active){
 if(g.puzzle==3&&g.px>=ARENA&&std::fabs(s.v)>1){
  float dist=std::fabs(s.x-g.bossX);
  s.dy=clampf((g.bossY-88-s.y)*16.f/std::fmax(35.f,dist),-13.f,13.f);
 }
 s.x+=s.v;''')
sub('if(s.active&&g.puzzle==3&&std::fabs(s.x-g.bossX)<74&&s.y>g.bossY-190&&s.y<g.bossY+5){s.active=false;if(vulnerable(g,s)){g.stagger=13;g.bossCombo++;if(--g.bossHp<=0&&!g.won){','''if(s.active&&g.puzzle==3&&g.px>=ARENA&&!g.won&&std::fabs(s.x-g.bossX)<86&&s.y>g.bossY-210&&s.y<g.bossY+24){
     s.active=false;{
      g.lastHit=vulnerable(g,s)?2:1;g.stagger=13;g.bossCombo++;
      g.bossHp=clampi(g.bossHp-g.lastHit,0,10);
      if(g.bossHp==0){''')
sub('opening?"ATAQUE AGORA":"PREPARANDO"', 'opening?"ATIRE":"PREPARANDO"')
sub('if(g.stagger){float p=', '''if(g.stagger){
 int hx=clampi(x,110,W-110),hy=clampi(y-218-(13-g.stagger)*2,212,550);
 panel(r,hx-82,hy-6,164,38);center(r,hx,hy,g.lastHit==2?"DUPLO -2":"ACERTO -1",2,g.lastHit==2?0xFFE062:0x8DFFCF);
 float p=''')
sub('if(g.puzzle==3){panel(r,770,90,486,65);', 'if(g.puzzle==3){panel(r,770,90,486,65);')
section('panel(r,770,160,486,30);center(r,1013,167,','\n if(g.puzzle<3){','''panel(r,770,160,486,46);
 center(r,1013,165,"SEGURE QUADRADO PARA ATIRAR",2,0x87FAD4);
 const char* bonus=g.level==19?(g.bossCombo%2?"SALTE E ATIRE":"AGACHE E ATIRE"):g.level==12?(g.bossCombo%2?"AGACHE E ATIRE":"ATIRE EM PE"):g.level==9?(g.bossCombo%3==0?"ATAQUE NORMAL":g.bossCombo%3==1?"SALTE E ATIRE":"AGACHE E ATIRE"):bossHints[g.level];
 char hint[90];std::snprintf(hint,sizeof(hint),"DANO DUPLO - %s",bonus);center(r,1013,190,hint,1,0xFFE487);}''')
sub('g.bossMode==1||g.bossMode==3','g.bossMode==1||g.bossMode==3')
sub('"ATAQUE NA PAUSA DO MALABARISTA"','"ATIRE EM PE"')
sub('NA PAUSA ','')
sub('case 1:return s.kind==1&&s.y<g.bossY-85;', 'case 1:return s.kind==1;')
sub('case 5:return s.y<g.bossY-85&&dist>115;', 'case 5:return (s.kind==1||s.kind==4||s.y<g.bossY-85)&&dist>115;')
sub('case 15:return s.kind==4&&s.y<g.bossY-80;', 'case 15:return s.kind==4;')
sub('if(g.mode==3&&g.round==1){','if(g.mode==1&&g.stagger==13&&!g.won)effect=g.lastHit==2?22:20;\n if(g.mode==3&&g.round==1){')
# Mark completed portals at three distances: floating medal, title, and map.
sub('item(12+n%4,x,0,z,180);','''item(12+n%4,x,0,z,180);
 if(g.trophies[n]){
  float top=194+4*std::sin(g.tick*.045f+n);
  for(int k=-1;k<=1;k+=2){
   face({x,top,z+9},{x+k*20.f,top-40,z+9},{x+k*6.f,top-31,z+9},0x13CE93,true);
  }
  ball({x,top,z+10},23,23,8,0xFFBC39,12,true);
  ball({x,top,z+18},18,18,5,0x126957,12,true);
  tube({x-11,top,z+25},{x-3,top-8,z+25},3,3,0xFFF6B1,6);
  tube({x-3,top-8,z+25},{x+12,top+9,z+25},3,3,0xFFF6B1,6);
 }''')
sub('for(int n=0;n<20;n++)ellipse(r,mx(portals[n].x),mz(portals[n].z),4,4,g.trophies[n]?0x75EBA9:0xF8C761);','''for(int n=0;n<20;n++){
 int px=mx(portals[n].x),py=mz(portals[n].z);
 if(g.trophies[n]){ellipse(r,px,py,6,6,0x127257);star(r,px,py,6,0xB7FFD5);}
 else ellipse(r,px,py,4,4,0xF8C761);}''')
sub('center(r,x,y+7,title,2,0xFFE4A7);','''center(r,x,y+7,title,2,g.trophies[i]?0xAEFFE2:0xFFE4A7);
 if(g.trophies[i]){
  box(r,x-91,y+34,182,29,0x075343);box(r,x-91,y+61,182,2,0xFFCF55);
  star(r,x-70,y+48,11,0xFFDC63);center(r,x+10,y+40,"CONCLUIDA",2,0xB8FFDA);
 }''')
sub('park3d::labelPos(portals[i].x,188,','park3d::labelPos(portals[i].x,g.trophies[i]?265:188,')
sub('p>=0?"ACAO - ENTRAR NA FASE":','p>=0?(g.trophies[p]?"FASE CONCLUIDA  /  ACAO PARA JOGAR DE NOVO":"ACAO - ENTRAR NA FASE"):')
sub(' minimap(r,g);',''' minimap(r,g);
 char count[40];std::snprintf(count,sizeof(count),"FASES   %02d/20",g.completed);
 panel(r,24,138,260,36);star(r,46,156,12,0xFFD569);txt(r,68,147,count,2,0xAEFFD2);''')
sub('tab==1&&g.trophies[i]?"OK"', 'tab==1&&g.trophies[i]?"CONCLUIDA"')
# Separate homebrew progress, saved only on a new story win. No writes from training.
sub('static int smokeTest(){','''static const char* medalFile="/data/SALS00001_medals21.bin";
static bool saveMedals(const State& st,const char* path){
 unsigned data[3]={0x53414C21u,0,0};
 for(int i=0;i<20;i++)if(st.trophies[i])data[1]|=1u<<i;
 data[2]=~data[1];
 FILE* f=std::fopen(path,"wb");if(!f)return false;
 bool ok=std::fwrite(data,sizeof(data),1,f)==1;
 return std::fclose(f)==0&&ok;
}
static bool loadMedals(State& st,const char* path){
 FILE* f=std::fopen(path,"rb");if(!f)return false;
 unsigned d[3]={};bool ok=std::fread(d,sizeof(d),1,f)==1;std::fclose(f);
 if(!ok||d[0]!=0x53414C21u||d[1]>=1048576u||d[2]!=~d[1])return false;
 st.completed=0;
 for(int i=0;i<20;i++){st.trophies[i]=bool(d[1]&(1u<<i));if(st.trophies[i])st.completed++;}
 return true;
}
static int smokeTest(){''')
sub('if(smoke)return smokeTest();','if(smoke)return smokeTest();\n loadMedals(g,medalFile);int savedCount=g.completed;bool sessionOnly=false;')
sub(' last=current;SDL_RenderPresent(r);frame++;',''' if(g.completed!=savedCount){savedCount=g.completed;sessionOnly=!saveMedals(g,medalFile);}
 if(sessionOnly&&g.mode==1&&g.won&&!g.rehearsal)center(r,640,474,"PROGRESSO DISPONIVEL SO NESTA SESSAO",2,0xFFD387);
 last=current;SDL_RenderPresent(r);frame++;''')
# Previous test asserted immunity during wind-up. Verify the normal/bonus distinction instead.
section('test.bossMode=1;Shot bad=', 'initActors(test);test.coins=20;', '''test.bossMode=1;Shot ordinary={test.bossX,float(FLOOR-40),1,0,true,0,test.bossX};
 test.level=0;if(!vulnerable(test,ordinary))return 62;
 test.level=4;if(vulnerable(test,ordinary))return 81;
 ordinary.kind=2;if(!vulnerable(test,ordinary))return 82;
 ''')
sub('vulnerable(', 'bonusHit(')
sub('case 0:return s.kind==0;case 1:', 'case 0:return s.kind==0&&g.bossMode==3;case 1:')
sub('test.level=0;if(!bonusHit(test,ordinary))return 62;', 'test.level=0;if(bonusHit(test,ordinary))return 62;test.bossMode=3;if(!bonusHit(test,ordinary))return 83;')
sub('"ATIRE EM PE","SALTE E ATIRE NO ALTO"', '"ATIRE EM PE NA PAUSA","SALTE E ATIRE NO ALTO"')
sub('3:0);g.cool=18;', '3:0);g.cool=arena?28:18;')
sub('g.cool==18&&prevCool!=18?', '(g.cool==18||g.cool==28)&&prevCool==0?')
p.write_text(s)
