var tm=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var level=$prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel');
var index=$prop('DataCorePlugin.GameRawData.Telemetry.Lap');
var active=$prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack');
if(tm==null||level==null||index==null||active===false||active===0)return '-';
var now=+(tm),f=+(level),lap=+(index);
if(!(Math.abs(f)<Infinity)||!(Math.abs(now)<Infinity)||!(Math.abs(lap)<Infinity)||now<0||f<0||f>1000||lap<0)return '-';
var measured=+($prop('DataCorePlugin.Computed.Fuel_LastLapConsumption'));
var used=+($prop('DataCorePlugin.Computed.Fuel_CurrentLapConsumption'));
var restart=root.time==null||now<root.time||now-root.time>=3||f-root.level>0.70||root.level-f>0.70||lap<root.lap||lap>root.lap+1;
if(restart){
 root.time=now;root.level=f;root.lap=lap;root.spent=0;root.complete=0;
 root.previous=(measured>0 && measured<200)?measured:0;root.full=false;
}
if(root.level>f)root.spent+=root.level-f;
if(lap>root.lap){
 if(root.full && root.spent>0.1){
  root.previous=root.spent;
  root.complete+=root.previous;
 }else if(measured>0 && measured<200){root.previous=measured;}
 root.full=true;root.spent=0;
}
root.time=now;root.level=f;root.lap=lap;
return @reading@;
