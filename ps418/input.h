  SDL_JoystickUpdate();
  if(prevPad!=pad||prevJoy!=joy){sticks=Controls18{};prevPad=pad;prevJoy=joy;}
  Input in{};int ax=0,ay=0,rx=0,dx=0,dy=0;
  if(pad){
   auto button=[&](auto b){return !!SDL_GameControllerGetButton(pad,b);};
   ax=SDL_GameControllerGetAxis(pad,SDL_CONTROLLER_AXIS_LEFTX);
   ay=SDL_GameControllerGetAxis(pad,SDL_CONTROLLER_AXIS_LEFTY);
   rx=SDL_GameControllerGetAxis(pad,SDL_CONTROLLER_AXIS_RIGHTX);
   dx=5*(button(SDL_CONTROLLER_BUTTON_DPAD_RIGHT)-button(SDL_CONTROLLER_BUTTON_DPAD_LEFT));
   dy=5*(button(SDL_CONTROLLER_BUTTON_DPAD_DOWN)-button(SDL_CONTROLLER_BUTTON_DPAD_UP));
   in.run=button(SDL_CONTROLLER_BUTTON_RIGHTSHOULDER);in.crouch=button(SDL_CONTROLLER_BUTTON_LEFTSHOULDER);
   in.jump=button(SDL_CONTROLLER_BUTTON_A);in.action=button(SDL_CONTROLLER_BUTTON_X)||button(SDL_CONTROLLER_BUTTON_B);
   in.back=button(SDL_CONTROLLER_BUTTON_Y);menuKey=button(SDL_CONTROLLER_BUTTON_START);
  }else if(joy){
   if(SDL_JoystickNumAxes(joy)>=2){ax=SDL_JoystickGetAxis(joy,0);ay=SDL_JoystickGetAxis(joy,1);}
   if(SDL_JoystickNumHats(joy)>0){int h=SDL_JoystickGetHat(joy,0);dx=5*(!!(h&SDL_HAT_RIGHT)-!!(h&SDL_HAT_LEFT));dy=5*(!!(h&SDL_HAT_DOWN)-!!(h&SDL_HAT_UP));}
   int n=SDL_JoystickNumButtons(joy);auto btn=[&](int b){return b<n&&SDL_JoystickGetButton(joy,b);};
   in.jump=btn(0);in.action=btn(1)||btn(2);in.back=btn(3);in.crouch=btn(4);in.run=btn(5);menuKey=btn(9);
  }
  sticks.apply(in,ax,ay,rx,dx,dy,!paused&&g.mode==1,digitalOnly&&(!joy||SDL_JoystickNumHats(joy)>0),freeCam&&pad&&!paused&&!g.mode);
