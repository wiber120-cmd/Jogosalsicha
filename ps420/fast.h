// Compose one 16:9 playfield before presenting. Interface stays at output resolution.
namespace fast20 {
constexpr int Wide=960,High=540,Strip=1140;
struct Image{int w,h;unsigned*data;};
static Image props[16],hero[3],font;
static unsigned layer[High][Wide],sky[High][Strip],ink;
static SDL_Texture* display=nullptr;
static int last=-1;static bool active=false;
static void keep(Image& im,int w,int h,const unsigned*src){
 if(!im.data)im.data=(unsigned*)std::malloc(w*h*4);
 if(im.data){im.w=w;im.h=h;std::memcpy(im.data,src,w*h*4);}
}
static inline unsigned tint(unsigned a,unsigned b,unsigned f){
 return 0xff000000u|((((a&0xff00ff)*(256-f)+(b&0xff00ff)*f)>>8)&0xff00ff)|((((a&0xff00)*(256-f)+(b&0xff00)*f)>>8)&0xff00);
}
static inline void over(unsigned& d,unsigned c){
 unsigned a=c>>24;
 if(a==255)d=c;else if(a)d=tint(d,c,a);
}
static inline int scale(int x){return (x*3+2)>>2;}
static void fill(SDL_Rect q){
 int l=clampi(scale(q.x),0,Wide),t=clampi(scale(q.y),0,High),r=clampi(scale(q.x+q.w),0,Wide),b=clampi(scale(q.y+q.h),0,High);
 for(int y=t;y<b;y++){
  if(ink>>24==255){for(int x=l;x<r;x++)layer[y][x]=ink;}
  else for(int x=l;x<r;x++)over(layer[y][x],ink);
 }
}
static void stroke(int x,int y,int u,int v){
 if(y==v){if(u<x){int k=x;x=u;u=k;}fill({x,y,u-x+1,1});return;}
 if(x==u){if(v<y){int k=y;y=v;v=k;}fill({x,y,1,v-y+1});return;}
 x=scale(x);y=scale(y);u=scale(u);v=scale(v);
 int dx=std::abs(u-x),sx=x<u?1:-1,dy=-std::abs(v-y),sy=y<v?1:-1,e=dx+dy;
 for(;;){if(unsigned(x)<Wide&&unsigned(y)<High)over(layer[y][x],ink);
 if(x==u&&y==v)break;int f=e*2;if(f>=dy){e+=dy;x+=sx;}if(f<=dx){e+=dx;y+=sy;}}
}
// Inverse map into a clipped destination, using fixed-point increments across scanlines.
static void draw(const Image& im,const SDL_Rect*cut,SDL_Rect d,float angle=0,const SDL_Point*pivot=nullptr,bool flip=false,unsigned mod=0){
 if(!im.data||d.w<=0||d.h<=0)return;
 SDL_Rect s=cut?*cut:SDL_Rect{0,0,im.w,im.h};
 float ox=pivot?pivot->x:d.w*.5f,oy=pivot?pivot->y:d.h*.5f;
 float cx=(d.x+ox)*.75f,cy=(d.y+oy)*.75f;
 float a=angle*.01745329252f,c=angle?std::cos(a):1,h=angle?std::sin(a):0;
 int l=scale(d.x),r=scale(d.x+d.w),t=scale(d.y),b=scale(d.y+d.h);
 if(angle){
  float rx=std::fmax(ox,d.w-ox)*.75f,ry=std::fmax(oy,d.h-oy)*.75f;
  int wx=int(rx*std::fabs(c)+ry*std::fabs(h))+2,wy=int(rx*std::fabs(h)+ry*std::fabs(c))+2;
  l=int(cx)-wx;r=int(cx)+wx;t=int(cy)-wy;b=int(cy)+wy;
 }
 l=clampi(l,0,Wide);r=clampi(r,0,Wide);t=clampi(t,0,High);b=clampi(b,0,High);
 if(l>=r||t>=b)return;
 float sx=65536.f*s.w/d.w,sy=65536.f*s.h/d.h;
 int du=int(c*1.33333333f*sx),dv=int(-h*1.33333333f*sy);
 float X=(l+.5f-cx)*1.33333333f;
 for(int y=t;y<b;y++){
  float Y=(y+.5f-cy)*1.33333333f;
  int u=int((ox+c*X+h*Y)*sx),v=int((oy-h*X+c*Y)*sy);
  for(int x=l;x<r;x++,u+=du,v+=dv){
   unsigned i=unsigned(u)>>16,j=unsigned(v)>>16;
   if(i>=unsigned(s.w)||j>=unsigned(s.h))continue;
   unsigned col=im.data[(s.y+j)*im.w+s.x+(flip?s.w-1-i:i)];
   if(mod)col=(col&0xff000000u)|(mod&0xffffff);
   over(layer[y][x],col);
  }
 }
}
static void begin(SDL_Renderer*r){
 if(!display){
  SDL_SetHint(SDL_HINT_RENDER_SCALE_QUALITY,"0");
  display=SDL_CreateTexture(r,SDL_PIXELFORMAT_ARGB8888,SDL_TEXTUREACCESS_STREAMING,Wide,High);
  SDL_SetHint(SDL_HINT_RENDER_SCALE_QUALITY,"1");
 }
 active=display&&font.data&&hero[0].data&&hero[1].data&&hero[2].data;
 for(auto &p:props)if(!p.data)active=false;
}
static void finish(SDL_Renderer*r){
 if(!active)return;
 active=false;
 if(SDL_UpdateTexture(display,nullptr,layer,Wide*4)<0||SDL_RenderCopy(r,display,nullptr,nullptr)<0){
  SDL_DestroyTexture(display);display=nullptr;last=-1;
 }
}
static void release(){
 for(auto& a:props)std::free(a.data);for(auto& a:hero)std::free(a.data);std::free(font.data);
 if(display)SDL_DestroyTexture(display);
}
}
