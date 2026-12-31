var raw=$prop('DataCorePlugin.GameRawData.Telemetry.LapCompleted');
var best=+($prop('DataCorePlugin.GameRawData.Telemetry.LapBestLapTime'));
var last=+($prop('DataCorePlugin.GameRawData.Telemetry.LapLastLapTime'));
var now=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var lap=+raw;
if(raw==null || root.prev==null || now<root.prev || lap<root.lap || !$prop('EngineIgnitionOn')){
    root.text='-';
    root.pending=false;
    root.best=null;
}else if(lap>root.lap){
    root.pending=true;
    root.ref=root.best;
    root.at=now;
    root.text='-';
}
if(root.pending && last>0 && (last!==root.value || now-root.at>=0.4)){
    if(root.ref>0){
        var v=Math.round(Math.abs(last-root.ref)*100);
        if(v<=9999)root.text=(last<root.ref && v>0?'-':'+')+Math.floor(v/100)+'.'+(v%100<10?'0':'')+(v%100);
    }
    root.pending=false;
}
if(best>0)root.best=best;
root.lap=lap;
root.prev=now;
root.value=last;
return root.text;
