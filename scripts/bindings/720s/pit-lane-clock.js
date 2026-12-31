var now=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var lane=!!$prop('IsInPitLane');
if(!lane||now<root.prev||now-root.prev>5)root.start=null;
if(!lane && +($prop('SpeedKmh'))>15)root.arrived=true;
if(lane && root.arrived && !root.lane && root.lane!=null)root.start=now;
root.lane=lane;root.prev=now;
return root.start==null ? 1 : Math.max(0,now-root.start);
