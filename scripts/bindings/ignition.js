// CAR
var raw=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var track=$prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack');
var key=$prop('EngineIgnitionOn'),now=+(raw);
var stopped=Math.abs(+($prop('SpeedKmh')))<STOP_SPEED;
if(track!=null && +(track)===0){root.active=false;root.garage=true;root.end=0;return false;}
if(key!=null && +(key)===0){root.active=false;root.keyOff=true;root.end=0;return false;}
if(track==null || +(track)!==1 || +(key)!==1 || raw==null || !(Math.abs(now)<Infinity))return false;
var fresh=!root.active || now<root.last-0.25;
if(fresh){root.rolling=false;root.start=now;root.end=stopped?now+BOOT_TIME:0;}
// RESET_LOGIC
if(!stopped && !root.rolling)root.end=0;
root.active=true;root.last=now;root.garage=false;root.keyOff=false;
var show=now<root.end-0.001;
return show;
