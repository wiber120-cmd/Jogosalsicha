#include <SDL2/SDL.h>
static void rect(SDL_Renderer*r,int x,int y,int w,int h,int R,int G,int B){SDL_Rect q={x,y,w,h};SDL_SetRenderDrawColor(r,R,G,B,255);SDL_RenderFillRect(r,&q);}
static void oval(SDL_Renderer*r,int x,int y,int a,int b,int R,int G,int B){SDL_SetRenderDrawColor(r,R,G,B,255);for(int j=-b;j<=b;j++){int i=a;while(i>0&&i*i*b*b+j*j*a*a>a*a*b*b)i--;SDL_RenderDrawLine(r,x-i,y+j,x+i,y+j);}}
static void tent(SDL_Renderer*r,int x,int y,int w,int h){for(int j=0;j<h/2;j++){int half=4+j*w/h;for(int i=-half;i<=half;i++){bool stripe=((i+half)*8/(2*half+1))%2;SDL_SetRenderDrawColor(r,stripe?245:175,stripe?220:35,stripe?165:65,255);SDL_RenderDrawPoint(r,x+i,y+j);}}for(int i=0;i<8;i++)rect(r,x-w/2+i*w/8,y+h/2,w/8,h/2,i%2?245:175,i%2?220:35,i%2?165:65);rect(r,x-w/10,y+h*3/4,w/5,h/4,45,25,70);rect(r,x-2,y-25,4,25,245,200,65);rect(r,x+2,y-25,24,12,220,45,65);}
static void clown(SDL_Renderer*r,int x,int y,int z,int walk){y-=z;oval(r,x+9,y+61+walk,10,5,190,35,50);oval(r,x+27,y+61-walk,10,5,190,35,50);rect(r,x+4,y+43,13,16,200,35,55);rect(r,x+19,y+43,13,16,200,35,55);oval(r,x+10,y+48,3,3,250,210,45);oval(r,x+25,y+52,3,3,45,160,220);oval(r,x+2,y+34,7,12,245,200,40);oval(r,x+34,y+34,7,12,45,170,85);rect(r,x+7,y+25,11,20,210,40,60);rect(r,x+18,y+25,12,20,35,90,210);oval(r,x+18,y+27,13,5,255,220,40);oval(r,x+18,y+12,13,13,242,200,155);oval(r,x+12,y+10,5,6,255,250,235);oval(r,x+24,y+10,5,6,255,250,235);oval(r,x+12,y+10,2,3,35,25,25);oval(r,x+24,y+10,2,3,35,25,25);oval(r,x+18,y+15,4,3,220,40,55);oval(r,x+18,y+20,8,3,255,250,235);oval(r,x+18,y+1,23,5,25,23,35);rect(r,x+6,y-10,12,10,200,40,60);rect(r,x+18,y-10,12,10,40,90,200);}
struct Coin { int x,y; bool taken; };
int main(){
 if(SDL_Init(SDL_INIT_VIDEO|SDL_INIT_JOYSTICK|SDL_INIT_GAMECONTROLLER)<0)return 1;
 SDL_Window* w=SDL_CreateWindow("Salsicha",SDL_WINDOWPOS_CENTERED,SDL_WINDOWPOS_CENTERED,1280,720,0);
 if(!w){SDL_Quit();return 2;}
 SDL_Renderer* r=SDL_CreateRenderer(w,-1,SDL_RENDERER_ACCELERATED|SDL_RENDERER_PRESENTVSYNC);
 if(!r)r=SDL_CreateRenderer(w,-1,SDL_RENDERER_SOFTWARE);
 if(!r){SDL_DestroyWindow(w);SDL_Quit();return 3;}
 SDL_GameController* pad=nullptr;
 SDL_Joystick* joy=nullptr;
 SDL_JoystickEventState(SDL_ENABLE);
 int x=640,y=550,score=0; bool running=true,resetHeld=false,jumpHeld=false; int z=0,vz=0,stage=1; SDL_Rect barriers[3]={{350,390,85,40},{700,510,85,40},{940,350,85,40}};
 Coin coins[10];for(int i=0;i<10;i++)coins[i]={120+i*110,350+(i%2)*130,false};
 while(running){
 SDL_Event e;while(SDL_PollEvent(&e)){if(e.type==SDL_QUIT)running=false;if(e.type==SDL_CONTROLLERDEVICEADDED&&!pad)pad=SDL_GameControllerOpen(e.cdevice.which);if(e.type==SDL_CONTROLLERDEVICEREMOVED&&pad&&!SDL_GameControllerGetAttached(pad)){SDL_GameControllerClose(pad);pad=nullptr;}}
 if(!pad)for(int i=0;i<SDL_NumJoysticks();i++)if(SDL_IsGameController(i)){pad=SDL_GameControllerOpen(i);if(pad)break;}
 if(joy&&!SDL_JoystickGetAttached(joy)){SDL_JoystickClose(joy);joy=nullptr;}
 if(!pad&&!joy&&SDL_NumJoysticks()>0)joy=SDL_JoystickOpen(0);
 SDL_JoystickUpdate();
 const Uint8* k=SDL_GetKeyboardState(nullptr);
 int dx=(k[SDL_SCANCODE_RIGHT]?5:0)-(k[SDL_SCANCODE_LEFT]?5:0),dy=(k[SDL_SCANCODE_DOWN]?5:0)-(k[SDL_SCANCODE_UP]?5:0);
 if(pad){int a=SDL_GameControllerGetAxis(pad,SDL_CONTROLLER_AXIS_LEFTX),b=SDL_GameControllerGetAxis(pad,SDL_CONTROLLER_AXIS_LEFTY);if(a>8000||a< -8000)dx=a/5500;if(b>8000||b< -8000)dy=b/5500;}
 if(pad){if(SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_DPAD_LEFT))dx=-5;if(SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_DPAD_RIGHT))dx=5;if(SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_DPAD_UP))dy=-5;if(SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_DPAD_DOWN))dy=5;}
 if(!pad&&joy){if(SDL_JoystickNumAxes(joy)>=2){int a=SDL_JoystickGetAxis(joy,0),b=SDL_JoystickGetAxis(joy,1);if(a>6000||a< -6000)dx=a/5000;if(b>6000||b< -6000)dy=b/5000;}if(SDL_JoystickNumHats(joy)>0){Uint8 h=SDL_JoystickGetHat(joy,0);if(h&SDL_HAT_LEFT)dx=-5;if(h&SDL_HAT_RIGHT)dx=5;if(h&SDL_HAT_UP)dy=-5;if(h&SDL_HAT_DOWN)dy=5;}}
 bool jump=k[SDL_SCANCODE_SPACE]||(pad&&SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_A))||(!pad&&joy&&SDL_JoystickNumButtons(joy)>0&&SDL_JoystickGetButton(joy,0));
 if(jump&&!jumpHeld&&z==0)vz=15;
 jumpHeld=jump; if(vz||z){z+=vz;vz--;if(z<=0){z=0;vz=0;}}
 bool reset=k[SDL_SCANCODE_R]||(pad&&SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_START));
 if(reset&&!resetHeld){x=640;y=550;score=0;z=0;vz=0;stage=1;for(int i=0;i<10;i++)coins[i].taken=false;}
 resetHeld=reset;
 int oldX=x,oldY=y; x+=dx;y+=dy;
 if(z<25){SDL_Rect feet={x,y+40,35,25};for(int i=0;i<3;i++)if(SDL_HasIntersection(&feet,&barriers[i])){x=oldX;y=oldY;break;}}
if(x<20)x=20;if(x>1220)x=1220;if(y<280)y=280;if(y>650)y=650;
 for(int j=0;j<280;j+=4)rect(r,0,j,1280,4,25+j/4,40+j/3,100+j/3);
 for(int j=280;j<720;j+=4)rect(r,0,j,1280,4,75+(j-280)/12,100+(j-280)/15,85+(j-280)/20);
 for(int j=300;j<720;j+=40){int w=160+(j-280)*2;rect(r,640-w/2,j,w,38,155,115,95);}
 oval(r,1080,65,30,30,255,220,125);
 tent(r,640,45,310,235);tent(r,230,125,160,155);tent(r,1040,125,160,155);
 for(int i=0;i<8;i++){int tx=35+i*170;rect(r,tx,255,5,40,95,55,35);oval(r,tx+2,250,17,24,35,105,75);}

 for(int i=0;i<10;i++){Coin &c=coins[i];if(!c.taken&&x<c.x+35&&x+35>c.x&&y<c.y+35&&y+55>c.y){c.taken=true;score++;}if(!c.taken){oval(r,c.x+12,c.y+12,12,12,170,100,20);oval(r,c.x+12,c.y+11,10,10,255,210,35);oval(r,c.x+9,c.y+7,3,3,255,245,150);}}
 for(int i=0;i<3;i++){SDL_SetRenderDrawColor(r,160,80,30,255);SDL_RenderFillRect(r,&barriers[i]);SDL_SetRenderDrawColor(r,255,190,80,255);SDL_RenderDrawRect(r,&barriers[i]);}
 SDL_Rect shadow={x,y+58,35,8};SDL_SetRenderDrawColor(r,55,35,55,255);SDL_RenderFillRect(r,&shadow);
 clown(r,x,y,z,(dx||dy)?int(SDL_GetTicks()/100%2)*4:0);
 for(int i=0;i<score;i++){SDL_Rect q={20+i*28,20,22,22};SDL_SetRenderDrawColor(r,255,210,30,255);SDL_RenderFillRect(r,&q);}
 if(score==10&&x>1150&&y<360&&stage<3){stage++;score=0;for(int i=0;i<10;i++){coins[i].taken=false;coins[i].y=330+((i+stage)%3)*95;}x=640;y=550;}
 for(int i=0;i<stage;i++){SDL_Rect marker={20+i*24,60,18,18};SDL_SetRenderDrawColor(r,100,190,255,255);SDL_RenderFillRect(r,&marker);}
 if(score==10){SDL_Rect gate={1160,280,70,80};SDL_SetRenderDrawColor(r,40,200,100,255);SDL_RenderFillRect(r,&gate);SDL_Rect win={440,35,400,45};SDL_SetRenderDrawColor(r,40,200,100,255);SDL_RenderFillRect(r,&win);}
 SDL_Rect status={1180,20,70,25};SDL_SetRenderDrawColor(r,pad||joy?30:220,pad||joy?210:40,40,255);SDL_RenderFillRect(r,&status);
 SDL_RenderPresent(r);SDL_Delay(16);
 }
 if(joy)SDL_JoystickClose(joy);if(pad)SDL_GameControllerClose(pad);SDL_DestroyRenderer(r);SDL_DestroyWindow(w);SDL_Quit();return 0;
}
