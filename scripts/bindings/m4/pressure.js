var raw=$prop('DataCorePlugin.GameRawData.Telemetry.@wheel@pressure'), v=$prop('TyrePressure@corner@'), u=$prop('TyrePressureUnit');
if(raw!=null && +(raw)>0 && (Math.abs(raw)<Infinity))return +(raw)/100;
var p=+(v);
if(p>0 && (Math.abs(p)<Infinity)){
 if(u==='Psi' || u==='psi' || u==='PSI')return p*0.0689475729;
 if(u==='Bar' || u==='bar' || u==='BAR')return p;
 if(u==='Kpa' || u==='kPa' || u==='kpa' || u==='KPa' || u==='KPA')return p/100;
}
var c=+($prop('DataCorePlugin.GameRawData.Telemetry.@wheel@coldPressure'));
return (Math.abs(c)<Infinity) && c>0 ? c/100 : '-';
