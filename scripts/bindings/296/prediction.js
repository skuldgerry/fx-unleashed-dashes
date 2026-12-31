var best=+($prop('DataCorePlugin.GameRawData.Telemetry.LapBestLapTime'));
var pit=+($prop('IsInPitLane'))>0;
var estimate=+($prop('PersistantTrackerPlugin.EstimatedLapTime_SessionBestBased'));
if(pit)return 0;
var valid=(Math.abs(estimate)<Infinity) && estimate>0 && (!(best>0)||Math.abs(estimate-best)<=best*0.5);
var value=valid?estimate:best;
return value>0 && (Math.abs(value)<Infinity) ? Math.round(value*100)/100:0;
