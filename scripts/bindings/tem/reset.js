var r=$prop('DataCorePlugin.GameRawData.Telemetry.RPM');
var status=$prop('DataCorePlugin.GameRawData.Telemetry.EnterExitReset');
var litres=$prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel');
var rpm=+(r==null?$prop('Rpms'):r);
var fuel=litres==null?NaN:+(litres);
var state=status==null?-1:+(status);
var reset=root.status===2 && (state===0 || state===1);
var starter=stopped && Math.abs(rpm-300)<20 && +($prop('EngineStarted'))===0;
if(fresh){root.gain=-1;root.crank=-1;}
else{
 var refill=(Math.abs(fuel)<Infinity) && (Math.abs(root.fuel)<Infinity) && fuel>root.fuel+0.08;
 if(stopped && (reset || refill))root.gain=now;
 if(starter && !root.starter)root.crank=now;
 if(now>=root.end && starter && root.gain>=0 && root.crank>=0 &&
    now-root.gain<0.4 && now-root.crank<0.4){
   root.rolling=true;root.end=now+6;root.gain=-1;root.crank=-1;
 }
}
root.status=state;root.fuel=fuel;root.starter=starter;
