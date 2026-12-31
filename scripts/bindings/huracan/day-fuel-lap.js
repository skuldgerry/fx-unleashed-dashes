var tm=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var level=$prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel');
var n=$prop('DataCorePlugin.GameRawData.Telemetry.Lap');
var track=$prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack');
if(track!=null && +(track)===0){root.ready=false;return '-';}
var now=+(tm), fuel=+(level), lap=+(n);
if(tm==null||level==null||n==null||!(Math.abs(now)<Infinity)||!(Math.abs(fuel)<Infinity)||!(Math.abs(lap)<Infinity)||
   now<0||fuel<0||fuel>1000||lap<0)return '-';
var result=+($prop('DataCorePlugin.GameRawData.Telemetry.LapLastLapTime'));
var clock=+($prop('DataCorePlugin.GameRawData.Telemetry.LapCurrentLapTime'));
var measured=+($prop('DataCorePlugin.Computed.Fuel_LastLapConsumption'));
var pit=+($prop('IsInPitLane'))===1;
var jump=!root.ready||now<root.when||now-root.when>=3||lap<root.lap||lap>root.lap+1;
var reset=jump||(!pit&&!root.pit&&fuel-root.prev>=0.7);
if(reset){
  root.full=false;root.pending=false;root.low=fuel;root.used=0;
  root.last=result>0&&(Math.abs(measured)<Infinity)&&measured>0?measured:0;
}else{
  if(fuel<root.low){root.used+=root.low-fuel;root.low=fuel;}
  else if(fuel-root.low>0.02)root.low=fuel;
  if(lap===root.lap+1){
    root.candidate=root.full&&root.used>0.1?root.used:0;
    root.pending=lap>1;root.limit=now+2;root.oldResult=root.result;
    root.used=0;root.low=fuel;root.full=true;
  }
  // The lap counter can lead the result.
  if(root.pending&&result>0&&(result!==root.oldResult||
       (clock>0&&root.clock>clock+1)||now>=root.limit)){
    root.last=root.candidate||((Math.abs(measured)<Infinity)&&measured>0?measured:0);
    root.pending=false;
  }
}
root.ready=true;root.when=now;root.lap=lap;root.clock=clock;root.prev=fuel;
root.pit=pit;root.result=result;
return result>0&&(Math.abs(result)<Infinity)&&root.last>0?root.last:0;
