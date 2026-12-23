// A single opaque 1520x720 backing store. Only scroll a source rectangle during play.
struct Panorama18 {unsigned* src;int w,h;};
static Panorama18 backgrounds[21]={};
static SDL_Texture *panCache=nullptr;
static int lastScene=-1;
static unsigned lerpRGB(unsigned a,unsigned b,unsigned f){
 return ((((a&0xff00ff)*(256-f)+(b&0xff00ff)*f)>>8)&0xff00ff)|
        ((((a&0xff00)*(256-f)+(b&0xff00)*f)>>8)&0xff00);
}
static void scenery18(SDL_Renderer*r,int scene,int cam){
 constexpr int width=W+240;
 if(!panCache)panCache=SDL_CreateTexture(r,SDL_PIXELFORMAT_ARGB8888,SDL_TEXTUREACCESS_STATIC,width,H);
 auto& im=backgrounds[scene];
 if(!panCache||!im.src){backdrop(r,levelTex[scene%20]);return;}
 if(lastScene!=scene){
  static unsigned copy[width*H];
  int u[width];for(int x=0;x<width;x++)u[x]=x*(im.w-1)*256/(width-1);
  for(int y=0;y<H;y++){
   int v=y*(im.h-1)*256/(H-1);
   const unsigned* a=im.src+(v>>8)*im.w;
   const unsigned* b=y+1==H?a:a+im.w;
   for(int x=0;x<width;x++){
    int i=u[x]>>8,f=u[x]&255,j=i+(x+1<width);
    unsigned c=lerpRGB(lerpRGB(a[i],a[j],f),lerpRGB(b[i],b[j],f),v&255);
    if(y<FLOOR){c=lerpRGB(c,0x271039,scene<5?14:28);if(scene>=5&&scene<10)c=lerpRGB(c,colors[scene],36);}
    copy[y*width+x]=0xff000000u|c;
   }
  }
  if(SDL_UpdateTexture(panCache,nullptr,copy,width*4)<0){backdrop(r,levelTex[scene%20]);return;}
  lastScene=scene;
 }
 SDL_Rect src={clampi(cam/36,0,240),0,W,H};SDL_RenderCopy(r,panCache,&src,nullptr);
}
