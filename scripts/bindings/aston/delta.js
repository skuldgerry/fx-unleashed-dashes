var ok=$prop('DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionBestLap_OK');
var d=$prop('DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionBestLap');
if(!ok || d==null || !(Math.abs(+d)<100))return '-';
var v=Math.round(Math.abs(+d)*100);
if(v>9999)return '-';
return (+d<0 && v>0?'-':'+')+Math.floor(v/100)+'.'+(v%100<10?'0':'')+(v%100);
