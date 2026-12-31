var now=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var lap=+($prop('DataCorePlugin.GameRawData.Telemetry.Lap'));
var running=+($prop('DataCorePlugin.GameRawData.Telemetry.LapCurrentLapTime'));
if(!(Math.abs(lap)<Infinity)||lap<0){root.last=null;return 0;}
if(root.last==null||now<root.when||now-root.when>3||lap<root.last||lap>root.last+1){root.shown=lap;root.wait=null;}
else if(lap>root.last)root.wait=now;
if(root.wait!=null && ((running>0 && running<3)||now-root.wait>1.1)){root.shown=lap;root.wait=null;}
root.last=lap;root.when=now;return root.shown;
