static bool loadPack(){
 FILE*f=std::fopen("/app0/assets/circo/arte.bin","rb");
 if(!f)f=std::fopen("assets/circo/arte.bin","rb");
 if(!f)return false;
 char magic[8];bool ok=std::fread(magic,1,8,f)==8&&!std::memcmp(magic,"SALSA017",8);
 for(unsigned i=0;ok&&i<93;i++){
  unsigned a[3];ok=std::fread(a,4,3,f)==3&&a[0]==i&&a[1]>=2&&a[2]>=2&&a[1]<=1672&&a[2]<=1024&&a[1]*a[2]<=1024*1024;
  if(ok&&i>=87&&i<=90)ok=a[1]==512&&a[2]==512;
  if(ok){unsigned n=a[1]*a[2];ok=std::fread(pixels,4,n,f)==n&&art(i,a[1],a[2]);}
 }
 std::fclose(f);return ok;
}
static int tab=0,row=0;
static const int counts[]={10,20,9,20};
static const int hubs[]={-2,-1,33,21,25,26,27,-3,-4,-5};
static const char* spots[]={"CONTINUAR","PRACA DO CIRCO","ALAMEDA DOS JOGOS","ZOOLOGICO","PARQUE LUNAR","PARQUE REAL","JARDIM DAS LUZES","SOM","CAMERA","MOVIMENTO"};
static const int games[]={22,23,24,28,29,30,31,32,20};
static bool muted=false;
static void menuDraw(){
 box(r,0,0,W,H,0x141227);
 if(park3d::dusk.p){backdrop(r,scenery[1]);alphaBox(r,0,0,W,H,0x110926,160);}
 panel(r,118,42,1044,629);center(r,640,69,"SALSICHA",5,0xFFD265);
 center(r,640,123,"O REINO MAGICO DO CIRCO    /    PS4    1.18",2,0xFFF0C0);
 const char* tabs[]={"PARQUE","FASES","MINIJOGOS","TREINO DE CHEFES"};
 for(int i=0;i<4;i++){box(r,142+i*250,172,244,48,i==tab?0xEBB64B:0x543348);center(r,264+i*250,188,tabs[i],2,i==tab?0x26142C:0xFFFADD);}
 int start=row/10*10;
 for(int i=start;i<counts[tab]&&i<start+10;i++){
  int y=239+(i-start)*31;
  if(i==row)box(r,200,y-4,880,29,0x99414C);
  const char*label=tab==0?spots[i]:tab==1?names[i]:tab==2?titles[i]:bosses[i];
  char str[88];std::snprintf(str,sizeof(str),"%s  %02d    %s    %s",row==i?">":" ",i+1,label,tab==0&&i==8?(freeCam?"ANALOGICO DIREITO":"FIXA"):tab==0&&i==9?(digitalOnly?"SO DIRECIONAL":"ANALOGICO E DIRECIONAL"):tab==0&&i==7?(muted?"DESLIGADO":"LIGADO"):tab==1&&g.trophies[i]?"OK":"");
  txt(r,232,y,str,2,row==i?0xFFDB6C:0xFFF2D6);
 }
 center(r,640,555,"ESQUERDA / DIREITA   TROCAR ABA     CIMA / BAIXO   ESCOLHER",2,0x90ECE3);
 center(r,640,588,"X   CONFIRMAR      TRIANGULO   VOLTAR       OPTIONS   MENU",2,0xFFF2D6);
 center(r,640,626,"X  PULAR     QUADRADO  ACAO     R1  CORRER     L1  AGACHAR",2,0xFFCF6E);
}
static int smokeTest(){
 for(int n=0;n<4;n++)for(row=0;row<counts[n];row++){tab=n;menuDraw();SDL_RenderPresent(r);}
 for(int i=-1;i<60;i++){
  if(i>33&&i<40)continue;
  stage(i);for(int j=0;j<3;j++){
   update(g,Input{});
   if(!g.mode){hubDraw(r,g);if(park3d::pixelsCount<1000)return 63;}
   else if(g.mode==1)phaseDraw(r,g);else if(g.mode==3)fairDraw(r,g);else miniDraw(r,g);
   SDL_RenderPresent(r);
  }
 }
 std::puts("PASS: native PS4 scenes, menu, bosses, park and midway");return 0;
}
int main(int argc,char**argv){
 if(argc>1&&std::strcmp(argv[1],"--self-test")==0)return selfTest();
 bool smoke=argc>1&&std::strcmp(argv[1],"--smoke")==0;
 int err=boot();if(err)return err;
 box(r,0,0,W,H,0x151328);center(r,640,308,"SALSICHA",5,0xFFCC68);center(r,640,390,"PREPARANDO O CIRCO",2,0xffffff);SDL_RenderPresent(r);
 if(!loadPack()){box(r,0,0,W,H,0x151328);center(r,640,335,"ERRO AO CARREGAR ARTE.BIN",3,0xFFCC68);SDL_RenderPresent(r);if(!smoke)SDL_Delay(6500);return 77;}
 if(smoke)return smokeTest();
 bool paused=false,wasMenu=false,wasJump=false,wasAction=false,wasBack=false,block=false;
 SDL_GameController*prevPad=nullptr;SDL_Joystick*prevJoy=nullptr;
 int oldX=0,oldY=0;Uint32 repeat=0;
