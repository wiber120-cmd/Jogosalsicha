from pathlib import Path
p=Path('game/console.cpp')
s=p.read_text()
def sub(old,new):
 global s
 assert old in s,old
 s=s.replace(old,new)
sub('PS4    1.19','PS4    1.20')
sub('SDL_RenderDrawLine(r,','stroke20(r,')
sub('SDL_RenderFillRect(r,&q);','if(fast20::active)fast20::fill(q);else SDL_RenderFillRect(r,&q);')
sub('static void color(SDL_Renderer*r,unsigned c,int a=255){',Path('ps420/fast.h').read_text()+'''
static void stroke20(SDL_Renderer*r,int x,int y,int a,int b){
 if(fast20::active)fast20::stroke(x,y,a,b);else SDL_RenderDrawLine(r,x,y,a,b);
}
static void color(SDL_Renderer*r,unsigned c,int a=255){
 if(fast20::active){fast20::ink=(c&0xffffff)|(unsigned(a)<<24);return;}
''')
sub('SDL_SetTextureColorMod(guiFont,','if(!fast20::active)SDL_SetTextureColorMod(guiFont,')
sub('SDL_RenderCopy(r,guiFont,&src,&dst);','if(fast20::active)fast20::draw(fast20::font,&src,dst,0,nullptr,false,c);else SDL_RenderCopy(r,guiFont,&src,&dst);')
sub('if(n!=SPRITE_WIDTH*SPRITE_HEIGHT)return nullptr;','''if(n!=SPRITE_WIDTH*SPRITE_HEIGHT)return nullptr;
fast20::keep(fast20::hero[palette==front_palette?0:palette==side_palette?1:2],SPRITE_WIDTH,SPRITE_HEIGHT,pixels);''')
sub('if(out==total){t=SDL_CreateTexture','if(out==total){if(&im==&font_atlas_image)fast20::keep(fast20::font,im.w,im.h,pix);t=SDL_CreateTexture')
sub('if(id>=30){props[id-30]=t;', 'if(id>=30){fast20::keep(fast20::props[id-30],w,h,pixels);props[id-30]=t;')
sub('if(!flip&&std::fabs(tilt)<10)SDL_RenderCopy','if(fast20::active)fast20::draw(fast20::props[id],nullptr,d,tilt,nullptr,flip);else if(!flip&&std::fabs(tilt)<10)SDL_RenderCopy')
for src,dst,angle in [('cut','d','angle'),('src','dst','tilt')]:
 token=f'SDL_RenderCopyEx(r,tex[t],&{src},&{dst},{angle},&pivot,flip);'
 sub(token,f'if(fast20::active)fast20::draw(fast20::hero[t],&{src},{dst},{angle},&pivot,flip!=SDL_FLIP_NONE);else '+token)
sub('if(!canvas){canvas=SDL_CreateTexture','if(!fast20::active&&!canvas){canvas=SDL_CreateTexture')
sub('if(SDL_UpdateTexture(canvas,nullptr,frame,S*4)<0)return false;', '''if(fast20::active){
 fast20::draw({S,S,frame},nullptr,{x-S/2,y-S+45,S,S});return true;}
 if(SDL_UpdateTexture(canvas,nullptr,frame,S*4)<0)return false;''')
sub(' constexpr int width=W+240;', ''' if(fast20::active){
  using namespace fast20;
  auto& bg=backgrounds[scene];
  if(last!=scene){
   int table[Strip];
   for(int x=0;x<Strip;x++)table[x]=x*(bg.w-1)*256/(Strip-1);
   for(int y=0;y<High;y++){
    int fy=y*(bg.h-1)*256/(High-1);
    const unsigned *a=bg.src+(fy>>8)*bg.w,*b=a+(y+1==High?0:bg.w);
    for(int x=0;x<Strip;x++){
     int i=table[x]>>8,j=i+(x+1<Strip),f=table[x]&255;
     unsigned pixel=tint(tint(a[i],a[j],f),tint(b[i],b[j],f),fy&255);
     if(y<465){pixel=tint(pixel,0x271039,scene<5?14:28);
      if(scene>=5&&scene<10)pixel=tint(pixel,colors[scene],36);}
     fast20::sky[y][x]=pixel;
    }
   }
   last=scene;
  }
  int off=clampi(cam/48,0,Strip-Wide);
  for(int y=0;y<High;y++)std::memcpy(layer[y],fast20::sky[y]+off,Wide*4);
  return;
 }
 constexpr int width=W+240;''')
sub(' scenery18(r,scene,cam);',' fast20::begin(r);scenery18(r,scene,cam);')
sub(' hud(r,g);panel(r,24,90',' fast20::finish(r);hud(r,g);panel(r,24,90')
sub('soundStop();park3d::release();','soundStop();fast20::release();park3d::release();')
sub('acc+=60*clampi(int(current-last),0,67);','acc+=60*clampi(int(current-last),0,g.mode==1?133:67);')
sub('unsigned period=paused||!g.mode?33:16;if(elapsed<period)SDL_Delay(period-elapsed);','''unsigned period=paused||!g.mode?33:16;
 if(elapsed<period)SDL_Delay(period-elapsed);''')
p.write_text(s)
