 Uint32 current=SDL_GetTicks();
 bool choose=(in.jump&&!wasJump)||(in.action&&!wasAction),cancel=in.back&&!wasBack,options=menuKey&&!wasMenu;
 wasMenu=menuKey;wasJump=in.jump;wasAction=in.action;wasBack=in.back;
 if(options){sticks.gate();paused=!paused;block=true;tab=row=0;oldX=oldY=0;repeat=current+200;}
 else if(paused){
  int dx=(in.x>2)-(in.x< -2),dy=(in.y>2)-(in.y< -2);
  if(dx!=oldX||dy!=oldY||int(current-repeat)>=0){
   if(dx){tab=(tab+4+dx)%4;row=0;}
   else if(dy)row=(row+dy+counts[tab])%counts[tab];
   repeat=current+((dx==oldX&&dy==oldY)?145:325);oldX=dx;oldY=dy;
  }
  if(cancel)paused=false;
  else if(choose){
   int dest=tab==0?hubs[row]:tab==1?row:tab==2?games[row]:40+row;
   if(dest==-3)muted=!muted;
   else if(dest==-4){freeCam=!freeCam;g.yaw=0;}
   else if(dest==-5)digitalOnly=!digitalOnly;
   else{if(dest!=-2)stage(dest);paused=false;}
  }
  block=true;
 }
 if(audioDevice&&(options||block))SDL_PauseAudioDevice(audioDevice,paused||muted);
 if(paused){menuDraw();acc=1000;}
 else{
  if(block){sticks.gate();in.x=in.y=in.turn=0;block=in.jump||in.action||in.back||menuKey;in.jump=in.action=in.back=false;}
  acc+=60*clampi(int(current-last),0,67);
  while(acc>=1000){int before=g.mode;updateWithSound(g,in);acc-=1000;if(before!=g.mode){sticks.gate();block=true;acc=0;break;}}
  if(!g.mode)hubDraw(r,g);else if(g.mode==1)phaseDraw(r,g);else if(g.mode==3)fairDraw(r,g);else miniDraw(r,g);
  if(!g.mode&&g.tick<420) {panel(r,420,18,440,44);center(r,640,30,"OPTIONS   MENU E VIAGEM RAPIDA",2,0xFFE49A);}
 }
 last=current;SDL_RenderPresent(r);frame++;
 Uint32 elapsed=SDL_GetTicks()-current;unsigned period=paused||!g.mode?33:16;if(elapsed<period)SDL_Delay(period-elapsed);
 }
 if(joy)SDL_JoystickClose(joy);if(pad)SDL_GameControllerClose(pad);
 soundStop();park3d::release();
 for(auto& set:park3d::decor)std::free(set.p);
 for(auto& set:park3d::parks)std::free(set.p);
 for(auto& set:park3d::rivals)std::free(set.p);
 SDL_DestroyRenderer(r);SDL_DestroyWindow(w);SDL_Quit();return 0;
}
