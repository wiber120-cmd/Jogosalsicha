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
Path('game/browser.cpp').write_text(s)
