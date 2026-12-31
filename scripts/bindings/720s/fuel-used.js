var tm=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var level=$prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel');
var active=$prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack');
if(tm==null||level==null||active===false||active===0)return '-';
var now=+(tm), fuel=+(level);
if(!(Math.abs(fuel)<Infinity)||!(Math.abs(now)<Infinity)||now<0||fuel<0||fuel>1000)return '-';
if(root.prev==null||now<root.when){root.used=0;root.prev=fuel;}
var dl=root.prev-fuel;
if(dl>0 && dl<0.7 && now-root.when<3)root.used+=dl;
root.prev=fuel;root.when=now;
return root.used;
