var tm=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var level=$prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel');
var active=$prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack');
if(tm==null||level==null||active===false||active===0)return '-';
var now=+(tm), fuel=+(level);
if(!(Math.abs(fuel)<Infinity)||!(Math.abs(now)<Infinity)||now<0||fuel<0||fuel>1000)return '-';
var n=$prop('DataCorePlugin.GameRawData.Telemetry.Lap');
var lap=+(n), measured=+($prop('DataCorePlugin.Computed.Fuel_LastLapConsumption'));
if(n==null||!(Math.abs(lap)<Infinity)||lap<0)return '-';
var timer=+($prop('DataCorePlugin.GameRawData.Telemetry.LapCurrentLapTime'));
var result=+($prop('DataCorePlugin.GameRawData.Telemetry.LapLastLapTime'));
var reset=root.prev==null||now<root.when||now-root.when>=3||lap<root.lap||lap>root.lap+1;
var newTime=result>0 && result!==root.result;
var rolled=timer>=0 && root.timer>timer+1;
if(reset||rolled||newTime||!(timer>0)||now>=root.publishBy)root.hold=false;
var wait=!reset && lap===root.lap+1 && root.lap>=1 && timer>2 && root.timer>0 && !newTime && !rolled;
root.timer=timer;root.result=result;
if(root.prev==null||now<root.when){
 root.last=measured>0?measured:0;root.current=0;root.full=false;
 root.prev=fuel;root.lap=lap;root.when=now;
}
var dl=root.prev-fuel;
if(now-root.when>=3||dl>=0.7||lap<root.lap||lap>root.lap+1){
 root.current=0;root.full=false;
}else if(dl>0){root.current+=dl;}
if(lap>root.lap){
 if(wait){root.frozen=root.last;root.hold=true;root.publishBy=now+2;}
 if(root.full && lap===root.lap+1 && root.current>0.1)root.last=root.current;
 else if(measured>0)root.last=measured;
 root.full=true;root.current=0;
}
root.prev=fuel;root.lap=lap;root.when=now;
return root.hold ? root.frozen : root.last;
