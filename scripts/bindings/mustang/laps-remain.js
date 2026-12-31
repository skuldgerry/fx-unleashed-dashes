var tm=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var level=$prop('DataCorePlugin.GameRawData.Telemetry.FuelLevel');
var ref=+($prop('DataCorePlugin.GameRawData.SessionData.DriverInfo.DriverCarEstLapTime'));
var lastTime=+($prop('DataCorePlugin.GameRawData.Telemetry.LapLastLapTime'));
var speed=+($prop('DataCorePlugin.GameData.NewData.SpeedKmh'));
var fuel=+(level), now=+(tm), laps=-1;
if(level!=null && (Math.abs(fuel)<Infinity) && fuel>=0 && fuel<=1000){
 var refOk=ref>10 && ref<3600;
 if(refOk && lastTime>10 && lastTime<3600 && lastTime>0.6*ref && lastTime<1.5*ref)ref=lastTime;
 if(tm!=null && (Math.abs(now)<Infinity) && now>=0 && ref>10 && ref<3600){
  if(root.when==null || now<root.when || now-root.when>=3 || fuel-root.level>0.75){
   root.flow=0.02455;
   root.when=now;
   root.level=fuel;
  }
  var dt=now-root.when, burn=root.level-fuel;
  if(dt>0){
   if(speed>=10 && burn>=0 && burn<0.7){
    root.flow+=(burn/dt-root.flow)*(1-Math.exp(-dt/300));
   }
   root.when=now;
   root.level=fuel;
  }
  if(root.flow>0.0001)laps=Math.max(0,fuel-0.27)/(root.flow*ref);
 }else{
  var rate=+($prop('DataCorePlugin.Computed.Fuel_LitersPerLap'));
  var available=+($prop('DataCorePlugin.Computed.Fuel_RemainingLaps'));
  if(!(rate>0))rate=+($prop('DataCorePlugin.Computed.Fuel_LastLapConsumption'));
  laps=available>0?available:(rate>0?fuel/rate:-1);
 }
}
var historyL=+($prop('FXProRpmSyncPlugin.MustangFuelLitresPerLap'));
if(level!=null && (Math.abs(fuel)<Infinity) && fuel>=0 && fuel<=110.1 && historyL>0 && historyL<=110){
 laps=Math.max(0,fuel-0.266667)/historyL;
}
var valid=(Math.abs(laps)<Infinity) && laps>=0 && laps<1000;
return valid?Math.round(laps*10)/10:"-";
