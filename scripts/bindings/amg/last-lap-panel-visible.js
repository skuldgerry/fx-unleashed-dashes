var clock=$prop('DataCorePlugin.GameRawData.Telemetry.SessionTime');
var done=$prop('DataCorePlugin.GameRawData.Telemetry.LapCompleted');
var now=+(clock),count=+(done);
var sec=+($prop('DataCorePlugin.GameRawData.Telemetry.LapLastLapTime'));
var cur=+($prop('DataCorePlugin.GameRawData.Telemetry.LapCurrentLapTime'));
var live=+($prop('DataCorePlugin.GameRawData.Telemetry.IsOnTrack'))===1 &&
         +($prop('EngineIgnitionOn'))===1;
if(!live || clock==null || done==null || !(Math.abs(now)<Infinity) || !(Math.abs(count)<Infinity) || count<0){
 root.prev=null;root.until=0;root.wait=null;return false;
}
var valid=(Math.abs(sec)<Infinity) && sec>0 && sec<3599.995;
var dt=now-root.prev;
if(root.prev==null || dt<0 || dt>2 || count<root.lap || count>root.lap+1){
 root.until=0;root.wait=null;root.updated=null;root.lastGood=valid?sec:null;
}else{
 if(valid && sec!==root.lastGood)root.updated=now;
 if(count>0 && count===root.lap+1){root.wait=now;root.until=0;root.continuous=valid;}
 if((sec<0 && (sec!==-1 || root.sec!==-1)) || sec>=3599.995){root.wait=null;root.updated=null;}
 if(root.wait!=null && now-root.wait>3)root.wait=null;
 if(!valid)root.continuous=false;
 var timed=root.continuous && cur>=0 && root.cur>cur+1 && Math.abs(root.cur+dt-cur-sec)<0.035;
 if(root.wait!=null && valid && ((root.updated!=null && root.updated>=root.wait-0.35) || timed)){
  root.until=now+5;root.wait=null;root.updated=null;
 }
}
if(valid)root.lastGood=sec;
root.sec=sec;root.prev=now;root.lap=count;root.cur=cur;
if(!valid)root.until=0;
return now<root.until-0.001;
