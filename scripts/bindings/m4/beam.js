var tm=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var now=+(tm), raw=$prop('DataCorePlugin.GameRawData.Telemetry.dcHeadlightFlash');
var down=raw===true||+(raw)===1;
if(tm==null || !(Math.abs(now)<Infinity) || +($prop('EngineIgnitionOn'))===0){
 root.last=null;root.held=down;return false;
}
if(root.last==null||now<root.last||now-root.last>1){
 root.start=null;root.slot=-1;
}
if(down && !root.held){root.start=now;root.slot=-1;}
root.last=now;root.held=down;
if(root.start==null)return false;
var slot=Math.floor((now-root.start)*4+0.0001);
var on=slot>=0 && slot<5 && root.slot!==slot;
root.slot=slot;
if(slot>=5)root.start=null;
return on && !$prop('PitLimiterOn');
