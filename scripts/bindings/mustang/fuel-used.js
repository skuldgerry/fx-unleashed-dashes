var now=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var fuel=+($prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel'));
var lap=+($prop('DataCorePlugin.GameRawData.Telemetry.Lap'));
var measured=+($prop('DataCorePlugin.Computed.Fuel_LastLapConsumption'));
var target=+($prop('DataCorePlugin.Computed.Fuel_LitersPerLap'));
if(!(Math.abs(fuel)<Infinity)||!(Math.abs(now)<Infinity)||!(Math.abs(lap)<Infinity)||fuel<0)return '-';
if(root.prev==null||now<root.when||now-root.when>5){
 root.used=0;root.current=0;root.last=measured>0?measured:0;root.diff=0;root.prev=fuel;root.lap=lap;
}
var spent=root.prev-fuel;
if(spent>0 && spent<0.7){root.current+=spent;root.used+=spent;}
if(spent< -0.75||lap<root.lap){root.current=0;}
if(lap>root.lap){
 if(root.lap>=1 && lap===root.lap+1 && root.current>0.1){
  var base=root.last>0?root.last:target;
  root.last=root.current;
  root.diff=base>0?root.last-base:0;
 }
 root.current=0;
}
root.prev=fuel;root.when=now;root.lap=lap;
return root.used;
