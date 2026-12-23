static const Spot fairs[]={{-76,313},{-490,330},{490,330}};
static const char* titles[]={"CHUVA DE ESTRELAS","BALOES NO AR","ROLA-ROLA"};
static const char* rules[]={"MOVA A CESTA PARA PEGAR 6 DAS 9 ESTRELAS","USE ACAO QUANDO A MIRA PASSAR NO BALAO   5 DE 8","USE ESQUERDA E DIREITA PARA EQUILIBRAR POR 10 S"};
static const unsigned neon[]={0x78FADA,0xFF93C0,0xFFCC5A};
static int booth(const State&g){return nearestSpot(g,fairs,3,68);}
static void enterFair(State&g,int id){
 g.mode=3;g.fair=id;g.round=0;g.points=g.tries=g.timer=g.flash=0;g.cart=640;g.seed=(g.tick%401)+27;g.aHeld=true;g.notice=0;g.talkNpc=-1;
}
static int mark(const State&g){return 290+(g.seed*71+g.tries*347+g.tries*g.tries*19)%700;}
static int cursor(const State&g){return 640+int(420*std::sin(g.timer*.033f));}
static void fairUpdate(State&g,const Input&i,bool act,bool back){
 if(back){g.mode=0;g.hvx=g.hvz=0;return;}
 if(g.round==2){if(act)enterFair(g,g.fair);return;}
 if(!g.round){if(act)g.round=1;return;}
 if(g.flash)g.flash--;
 g.timer++;
 bool end=false,win=false;
 if(g.fair==0){
  g.cart=clampf(g.cart+1.75f*i.x,225,1055);
  if(g.timer%96==88){if(std::fabs(g.cart-mark(g))<=85){g.points++;g.flash=17;}g.tries++;}
  win=g.points>=6;end=g.tries>=9;
 }else if(g.fair==1){
  if(act){if(std::abs(cursor(g)-mark(g))<=65){g.points++;g.flash=15;}g.tries++;}
  win=g.points>=5;end=g.tries>=8;
 }else{
  g.cart+=i.x*.99f+3.6f*std::sin(.029f*g.timer)+1.7f*std::cos(.072f*g.timer)+(g.cart-640)*.006f;
  g.points=g.timer/60;end=std::fabs(g.cart-640)>279;win=!end&&g.timer>=600;
 }
 if(end||win){g.round=2;g.flash=win?1:0;if(win){g.coins+=25;g.miniWins++;}}
}
static bool doubleJump(int n){return n==1||n==3||n==9;}
static void fairDraw(SDL_Renderer*r,const State&g){
 backdrop(r,levelTex[1+g.fair*3]);alphaBox(r,0,0,W,H,0x120B28,155);
 panel(r,100,86,1080,530);unsigned c=neon[g.fair];
 for(int k=0;k<27;k++){ellipse(r,120+k*40,105,5,5,(k+g.tick/18)%3?0xFFDF96:c);ellipse(r,120+k*40,596,5,5,0xFFC059);}
 center(r,640,132,titles[g.fair],4,c);center(r,640,194,rules[g.fair],2,0xFFF5DA);
 if(g.round==2){
 for(int j=-1;j<=1;j++)star(r,640+j*92,320,j?26:40,g.flash?0xFFCF59:0x967F99);
 center(r,640,407,g.flash?"BRAVO! +25 MOEDAS":"QUASE! TENTE NOVAMENTE",4,0xFFE79A);
 center(r,640,505,"ACAO PARA REPETIR   VOLTAR PARA SAIR",2,0xFFFFFF);return;
 }
 int x=mark(g),y=266+(g.timer%96)*3;
 if(!g.fair){
 if(g.timer%96<88){softEllipse(r,x,y,45,45,0xFFB830,80);star(r,x,y,26,0xFFCA3F);star(r,x,y,14,0xFFF8C1);}
 int a=int(g.cart);quad(r,a-79,524,a+79,524,a+57,572,a-57,572,0xB73556);
 box(r,a-85,522,170,9,0xFFD77B);star(r,a,551,15,0xFFDE69);
 }else if(g.fair==1){
 box(r,208,386,864,3,0x534267);line(r,x,447,x-9,528,0xF5D792);
 ellipse(r,x,387,64,72,c);ellipse(r,x-26,355,12,19,0xFFF2DF);tri(r,x,452,x-9,467,x+9,467,c);
 int a=cursor(g);box(r,a-3,290,6,196,0xFFDE73);box(r,a-35,384,70,6,0xFFFFFF);
 }else{
 box(r,275,440,730,12,0xC54159);box(r,360,440,560,12,c);
 int a=int(g.cart);ellipse(r,a,416,24,24,0xF8B043);ellipse(r,a,416,15,15,0x96385F);box(r,a-85,381,170,12,0xFFCD86);hero(r,a,382,126,0,g.anim);
 box(r,360,496,560,8,0x675069);box(r,360,496,g.timer*560/600,8,c);
 }
 char score[80];std::snprintf(score,sizeof(score),"ACERTOS %d    TENTATIVAS %d/%d",g.points,g.tries,g.fair?8:9);
 if(g.fair==2)std::snprintf(score,sizeof(score),"TEMPO %d/10 S",g.points);
 center(r,640,230,score,2,g.flash?0x8BFFBA:c);
 if(!g.round){panel(r,365,338,550,62);center(r,640,354,"ACAO PARA COMECAR",3,0xFFDE80);}
 center(r,640,632,"PREMIO 25 MOEDAS     VOLTAR PARA SAIR",2,0xFFF2D1);
}
