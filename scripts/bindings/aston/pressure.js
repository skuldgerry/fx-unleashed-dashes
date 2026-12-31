var raw=$prop('DataCorePlugin.GameRawData.Telemetry.@wheel@pressure');
if(+raw>0 && +raw<1000)return +raw/6.89475729;
var value=+($prop('TyrePressure@corner@'));
var unit=$prop('TyrePressureUnit');
if(value>0 && value<1000){
    if(unit==='Psi' || unit==='PSI' || unit==='psi')return value;
    if(unit==='Bar' || unit==='bar' || unit==='BAR')return value/0.0689475729;
    if(unit==='kPa' || unit==='Kpa' || unit==='KPA' || unit==='KPa' || unit==='kpa')return value/6.89475729;
}
var cold=+($prop('DataCorePlugin.GameRawData.Telemetry.@wheel@coldPressure'));
return cold>0 && cold<1000 ? cold/6.89475729 : '-';
