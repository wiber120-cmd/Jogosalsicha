#include <SDL2/SDL.h>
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
 int x=640,y=550,score=0; bool running=true,resetHeld=false;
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
 bool reset=k[SDL_SCANCODE_R]||(pad&&SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_START));
 if(reset&&!resetHeld){x=640;y=550;score=0;for(int i=0;i<10;i++)coins[i].taken=false;}
 resetHeld=reset;
 x+=dx;y+=dy;if(x<20)x=20;if(x>1220)x=1220;if(y<280)y=280;if(y>650)y=650;
 SDL_SetRenderDrawColor(r,25,40,90,255);SDL_RenderClear(r);
 SDL_Rect ground={0,280,1280,440};SDL_SetRenderDrawColor(r,100,65,95,255);SDL_RenderFillRect(r,&ground);
 for(int i=0;i<10;i++){SDL_Rect tent={140+i*100,90,100,190};SDL_SetRenderDrawColor(r,i%2?240:180,i%2?210:35,i%2?150:55,255);SDL_RenderFillRect(r,&tent);}
 for(int i=0;i<10;i++){Coin &c=coins[i];if(!c.taken&&x<c.x+35&&x+35>c.x&&y<c.y+35&&y+55>c.y){c.taken=true;score++;}if(!c.taken){SDL_Rect q={c.x,c.y,24,24};SDL_SetRenderDrawColor(r,255,210,30,255);SDL_RenderFillRect(r,&q);}}
 SDL_Rect body={x,y+20,35,45},head={x+5,y,25,25},hat={x-5,y-5,45,9};SDL_SetRenderDrawColor(r,30,90,230,255);SDL_RenderFillRect(r,&body);SDL_SetRenderDrawColor(r,255,220,180,255);SDL_RenderFillRect(r,&head);SDL_SetRenderDrawColor(r,20,20,25,255);SDL_RenderFillRect(r,&hat);
 for(int i=0;i<score;i++){SDL_Rect q={20+i*28,20,22,22};SDL_SetRenderDrawColor(r,255,210,30,255);SDL_RenderFillRect(r,&q);}
 if(score==10){SDL_Rect win={440,35,400,45};SDL_SetRenderDrawColor(r,40,200,100,255);SDL_RenderFillRect(r,&win);}
 SDL_Rect status={1180,20,70,25};SDL_SetRenderDrawColor(r,pad||joy?30:220,pad||joy?210:40,40,255);SDL_RenderFillRect(r,&status);
 SDL_RenderPresent(r);SDL_Delay(16);
 }
 if(joy)SDL_JoystickClose(joy);if(pad)SDL_GameControllerClose(pad);SDL_DestroyRenderer(r);SDL_DestroyWindow(w);SDL_Quit();return 0;
}
