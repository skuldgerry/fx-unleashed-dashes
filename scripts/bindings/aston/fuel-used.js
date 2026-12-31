var fuel=$prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel');
var raw=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var lane=$prop('DataCorePlugin.GameRawData.Telemetry.OnPitRoad');
if(lane==null)lane=$prop('IsInPitLane');
var driving=$prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack');
if(fuel==null || raw==null || driving===false || driving===0){
    root.last=null;
    return '-';
}
var level=+fuel, now=+raw;
if(!(level>=0 && level<1000 && now>=0 && now<Infinity))return '-';
if(root.last==null || now<root.time || level>root.last+0.5 || lane===true || +lane===1){
    root.base=level;
}
root.last=level;
root.time=now;
return Math.max(0,root.base-level);
