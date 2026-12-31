var tm=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var level=$prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel');
var active=$prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack');
if(tm==null||level==null||active===false||active===0)return '-';
var now=+(tm), fuel=+(level);
if(!(Math.abs(fuel)<Infinity)||!(Math.abs(now)<Infinity)||now<0||fuel<0||fuel>1000)return '-';
var n=$prop('DataCorePlugin.GameRawData.Telemetry.Lap');
var lap=+(n), measured=+($prop('DataCorePlugin.Computed.Fuel_LastLapConsumption'));
if(n==null||!(Math.abs(lap)<Infinity)||lap<0)return '-';
var raw=$prop('DataCorePlugin.GameRawData.Telemetry.LapCurrentLapTime');
var timer=+(raw),hasClock=raw!=null && (Math.abs(timer)<Infinity) && timer>=0;
var result=+($prop('DataCorePlugin.GameRawData.Telemetry.LapLastLapTime'));
var reset=root.prev==null||now<root.when||now-root.when>=3||lap<root.lap||lap>root.lap+1;
var changed=!reset && lap===root.lap+1;
var published=result>0 && result!==root.result;
var rolled=hasClock && root.timer>timer+1;
var fresh=hasClock && timer>0 && root.timer===0;
var delta=root.prev-fuel;
if(reset||delta>=0.7){
 if(reset && (root.prev==null||now<root.when||lap<root.lap))root.last=measured>0?measured:0;
 root.current=0;root.full=false;root.pending=false;
}else{
 if(delta>0)root.current+=delta;
 if(changed){
  root.pending=true;root.limit=now+2;root.start=lap===1;
  root.line=root.current;
 }
 if(root.pending){
  var timeout=now>=root.limit;
  var tick=!hasClock || published || rolled || fresh || (root.start && timer>0);
  if(tick||timeout){
   var used=tick?root.current:root.line;
   if(root.full && used>0.1)root.last=used;
   else if(!root.start && measured>0)root.last=measured;
   root.full=true;root.current=Math.max(0,root.current-used);root.pending=false;
  }
 }
}
root.timer=timer;root.result=result;root.prev=fuel;root.lap=lap;root.when=now;
return root.last;
