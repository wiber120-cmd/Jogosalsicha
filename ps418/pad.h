// Normalize signed stick samples only after observing neutral. Never treat raw axis 2 as a camera.
struct Axis18{
 int center=0,first=0,count=0;
 bool ready=false,active=false;
 int sample(int raw){
  if(!ready){
   if(std::abs(raw)>15500){count=0;return 0;}
   if(!count||std::abs(raw-first)>2200){first=raw;count=1;return 0;}
   if(++count<9)return 0;
   center=(first+raw)/2;ready=true;return 0;
  }
  int delta=raw-center,m=std::abs(delta);
  if(m<=(active?7300:9800)){active=false;return 0;}
  active=true;
  int span=(delta>0?32767-center:32768+center)-7300;
  return (delta>0?1:-1)*clampi(1+(m-7300)*5/span,1,5);
 }
};
struct Controls18{
 Axis18 x,y,cam;
 bool blocked=true;
 void gate(){blocked=true;}
 void apply(Input& i,int a,int b,int turn,int dx,int dy,bool inLevel,bool digital,bool allowCam){
  int lx=x.sample(a),ly=y.sample(b),rx=cam.sample(turn);
  if(inLevel&&lx&&std::abs(ly)<4)ly=0;
  if(std::abs(lx)>=4&&std::abs(ly)==1)ly=0;
  if(std::abs(ly)>=4&&std::abs(lx)==1)lx=0;
  if(dx||dy||digital){lx=dx;ly=dy;}
  i.x=i.y=i.turn=0;
  if(blocked){
   if(!lx&&!ly&&(!allowCam||!rx))blocked=false;
   return;
  }
  i.x=lx;i.y=ly;i.turn=allowCam&&!inLevel&&std::abs(rx)>=2?rx:0;
 }
};
static bool digitalOnly=false,freeCam=false;
static Controls18 sticks;
