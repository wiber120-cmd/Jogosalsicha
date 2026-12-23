from pathlib import Path
p=Path('game/console.cpp')
s=p.read_text()
a=s.index(' w=SDL_CreateWindow(')
b=s.index(' tex[0]=spriteTexture',a)
s=s[:a]+''' // Keep all game coordinates in 16:9, independent of the display buffer.
 const int displayW=1920,displayH=1080;
 SDL_SetHint(SDL_HINT_RENDER_SCALE_QUALITY,"1");
 for(int attempt=0;attempt<3&&!r;attempt++){
  Uint32 flags=attempt==0?SDL_WINDOW_FULLSCREEN:attempt==1?SDL_WINDOW_FULLSCREEN_DESKTOP:SDL_WINDOW_BORDERLESS;
  w=SDL_CreateWindow("Salsicha - O Reino Magico do Circo",0,0,displayW,displayH,flags);
  if(!w)continue;
  r=SDL_CreateRenderer(w,-1,SDL_RENDERER_ACCELERATED|SDL_RENDERER_PRESENTVSYNC);
  if(!r)r=SDL_CreateRenderer(w,-1,SDL_RENDERER_SOFTWARE);
  if(r&&SDL_RenderSetLogicalSize(r,W,H)<0){SDL_DestroyRenderer(r);r=nullptr;}
  if(!r){SDL_DestroyWindow(w);w=nullptr;}
 }
 if(!r){SDL_Quit();return 3;}
 SDL_SetRenderDrawBlendMode(r,SDL_BLENDMODE_BLEND);
''' +s[b:]
s=s.replace('PS4    1.18','PS4    1.19')
p.write_text(s)
