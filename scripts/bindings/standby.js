var track=$prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack');
var key=$prop('EngineIgnitionOn');
var game=$prop('CurrentGame')||'';
var outside=track===false || (track!=null && +(track)===0 && (game==='' || game==='IRacing' || game==='iRacing' || game==='iracing' || game==='IRACING'));
return outside ||
       (key!=null && +(key)===0 && Math.abs(+($prop('SpeedKmh')))<STOP_SPEED);
