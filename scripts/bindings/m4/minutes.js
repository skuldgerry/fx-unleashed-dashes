var now=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var moving=+($prop('SpeedKmh'))>=10;
if(!(Math.abs(now)<Infinity))return 0;
if(root.prev==null || now<root.prev || now-root.prev>10 || (!$prop('EngineIgnitionOn') && !moving))root.start=null;
if(root.start==null && moving)root.start=now;
root.prev=now;
return root.start==null?0:Math.min(999,Math.floor((now-root.start)/60));
