var now=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var lap=+($prop('DataCorePlugin.GameRawData.Telemetry.LapCompleted'));
var seconds=+($prop('DataCorePlugin.GameRawData.Telemetry.LapLastLapTime'));
if(!(Math.abs(now)<Infinity)||!(Math.abs(seconds)<Infinity)||!(Math.abs(lap)<Infinity))return false;
if(root.prev==null||now<root.prev||now-root.prev>3||lap<root.lap||!$prop('EngineIgnitionOn')){
    root.until=0;
}else if(lap>0 && seconds>0 && seconds!==root.seconds){
    root.until=now+5;
}
root.lap=lap;root.seconds=seconds;root.prev=now;
return now<root.until;
