var now=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var fuel=+($prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel'));
var lap=+($prop('DataCorePlugin.GameRawData.Telemetry.Lap'));
var measured=+($prop('DataCorePlugin.Computed.Fuel_LastLapConsumption'));
var target=+($prop('DataCorePlugin.Computed.Fuel_LitersPerLap'));
if(!(Math.abs(fuel)<Infinity)||!(Math.abs(now)<Infinity)||!(Math.abs(lap)<Infinity)||fuel<0)return '-';
var timer=+($prop('DataCorePlugin.GameRawData.Telemetry.LapCurrentLapTime'));
var result=+($prop('DataCorePlugin.GameRawData.Telemetry.LapLastLapTime'));
var reset=root.prev==null||now<root.when||now-root.when>=3||lap<root.lap||lap>root.lap+1;
var newTime=result>0 && result!==root.result;
var rolled=timer>=0 && root.timer>timer+1;
if(reset||rolled||newTime||!(timer>0)||now>=root.publishBy)root.hold=false;
var wait=!reset && lap===root.lap+1 && root.lap>=1 && timer>2 && root.timer>0 && !newTime && !rolled;
root.timer=timer;root.result=result;
if(root.prev==null||now<root.when||now-root.when>5){
 root.hasFinish=false;root.used=0;root.current=0;root.last=measured>0?measured:0;root.diff=0;root.prev=fuel;root.lap=lap;
}
var spent=root.prev-fuel;
if(spent>0 && spent<0.7){root.current+=spent;root.used+=spent;}
if(spent< -0.75||lap<root.lap){root.current=0;}
if(lap>root.lap){
 if(wait){root.frozen=root.diff;root.hold=true;root.publishBy=now+2;}
 if(root.lap>=1 && lap===root.lap+1 && root.current>0.1){
  var base=root.last>0?root.last:target;
  root.last=root.current;root.hasFinish=true;
  root.diff=base>0?root.last-base:0;
 }
 root.current=0;
}
root.prev=fuel;root.when=now;root.lap=lap;
var historyL=+($prop('FXProRpmSyncPlugin.MustangFuelLitresPerLap'));
if(root.hasFinish && !root.hold && historyL>0 && historyL<=110)root.diff=root.last-historyL;
return root.hold ? root.frozen : root.diff;
