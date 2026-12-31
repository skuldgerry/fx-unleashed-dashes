var mask=+($prop('DataCorePlugin.GameRawData.Telemetry.EngineWarnings'));
return !(!!$prop('EngineIgnitionOn') && (Math.abs(mask)<Infinity) && Math.floor(mask/4)%2===1);
