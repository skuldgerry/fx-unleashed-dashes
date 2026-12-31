var ok=$prop('DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionBestLap_OK');
var raw=$prop('DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionBestLap');
var lap=+($prop('DataCorePlugin.GameRawData.Telemetry.LapCompleted'));
if(+(ok)!==1 && lap>=0){
 ok=$prop('DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK');
 raw=$prop('DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap');
}
var n=+(raw);
var valid=+(ok)===1 && raw!=null && raw!=='' && (Math.abs(n)<Infinity) && Math.abs(n)<100;
var t=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var cur=+($prop('DataCorePlugin.GameRawData.Telemetry.LapCurrentLapTime'));
var live=+($prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack'))===1 && +($prop('EngineIgnitionOn'))===1;
var close=live && root.live && t>=root.prev && t-root.prev<0.6 && cur>=root.cur && cur>3;
if(!close || lap!==root.lap || !(t<root.end))root.hold=null;
if(close && lap>0 && lap===root.lap+1 && root.last!=null){
 root.hold=root.last;root.end=t+3;
}
root.last=valid?n:null;root.live=live;root.prev=t;root.cur=cur;root.lap=lap;
if(root.hold!=null){n=root.hold;valid=true;}
if(!valid)return '';
var c=Math.round(Math.abs(n)*100),h=c%100;
return (n<0?'-':'+')+Math.floor(c/100)+'.'+(h<10?'0':'')+h;
