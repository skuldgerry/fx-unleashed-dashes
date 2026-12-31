var ok=$prop('DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK');
var d=+($prop('DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap'));
if(!ok||!(Math.abs(d)<Infinity))return '40:00';
var ticks=Math.min(9999,Math.round(Math.abs(d)*100));
var s=Math.floor(ticks/100);
var t=ticks%100;
return (d<0?'-':'')+(s<10?'0':'')+s+':'+(t<10?'0':'')+t;
