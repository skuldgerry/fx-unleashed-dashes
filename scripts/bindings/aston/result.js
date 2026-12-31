var stamp=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var lap=+($prop('DataCorePlugin.GameRawData.Telemetry.LapCompleted'));
var result=+($prop('DataCorePlugin.GameRawData.Telemetry.LapLastLapTime'));
var now=+stamp;
if(stamp==null || !(Math.abs(now)<Infinity) || !(Math.abs(lap)<Infinity))return false;
if(root.last==null || now<root.last || now-root.last>3 || lap<root.lap || !$prop('EngineIgnitionOn') || $prop('PitLimiterOn')){
    root.until=0;
    root.trigger=0;
}else{
    if(lap===root.lap+1 && lap>0)root.trigger=now+2;
    if(root.trigger>now && result>0 && (result!==root.result || now>=root.trigger-1.6)){
        root.until=now+5;
        root.trigger=0;
    }
}
root.lap=lap;
root.last=now;
root.result=result;
return now<root.until;
