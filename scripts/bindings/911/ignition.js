// 911
var raw=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var track=$prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack');
var key=$prop('EngineIgnitionOn'),now=+(raw);
var stopped=Math.abs(+($prop('SpeedKmh')))<4;
if(track!=null && +(track)===0){root.active=false;root.garage=true;root.end=0;return false;}
if(key!=null && +(key)===0){root.active=false;root.keyOff=true;root.end=0;return false;}
if(track==null || +(track)!==1 || +(key)!==1 || raw==null || !(Math.abs(now)<Infinity))return false;
var fresh=!root.active || now<root.last-0.25;
if(fresh){root.rolling=false;root.start=now;root.end=stopped?now+(root.keyOff && !root.garage?5.48:5.95):0;}
var r=$prop('DataCorePlugin.GameRawData.Telemetry.RPM');
var status=$prop('DataCorePlugin.GameRawData.Telemetry.EnterExitReset');
var litres=$prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel');
var rpm=+(r==null?$prop('Rpms'):r);
var fuel=litres==null?NaN:+(litres);
var state=status==null?-1:+(status);
var reset=root.status===2 && (state===0 || state===1);
var starter=stopped && Math.abs(rpm-300)<20 && +($prop('EngineStarted'))===0;
if(fresh){root.gain=-1;root.crank=-1;}
else{
 var refill=(Math.abs(fuel)<Infinity) && (Math.abs(root.fuel)<Infinity) && fuel>root.fuel+0.08;
 if(stopped && (reset || refill))root.gain=now;
 if(starter && !root.starter)root.crank=now;
 if(now>=root.end && starter && root.gain>=0 && root.crank>=0 &&
    now-root.gain<0.4 && now-root.crank<0.4){
   root.rolling=true;root.end=now+6;root.gain=-1;root.crank=-1;
 }
}
root.status=state;root.fuel=fuel;root.starter=starter;
if(!stopped && !root.rolling)root.end=0;
root.active=true;root.last=now;root.garage=false;root.keyOff=false;
var show=now<root.end-0.001;
return show;
