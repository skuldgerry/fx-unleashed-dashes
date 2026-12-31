var now=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var hit=!!$prop('DataCorePlugin.GameRawData.Telemetry.dcHeadlightFlash');
if(now<root.prev||now-root.prev>2)root.start=null;
if(hit && !root.on)root.start=now;
root.on=hit;root.prev=now;
var dt=now-root.start;
return root.start!=null && dt>=0 && dt<1.34 && Math.floor((dt+.003)/.125)%2===0;
