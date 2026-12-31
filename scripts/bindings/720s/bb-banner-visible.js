var now=+($prop('DataCorePlugin.GameRawData.Telemetry.SessionTime'));
var tc=+($prop('TCLevel')), ab=+($prop('ABSLevel')), pit=!!$prop('PitLimiterOn');
if(!(Math.abs(now)<Infinity)||!(Math.abs(tc)<Infinity)||!(Math.abs(ab)<Infinity)||tc<0||ab<0){root.valid=false;root.mode=0;return false;}
var raw=$prop('DataCorePlugin.GameRawData.Telemetry.dcBrakeBias');
var bias=+(raw==null?$prop('BrakeBias'):raw);
var bb=(Math.abs(bias)<Infinity)&&bias>0&&bias<100?bias:null;
var moved=bb!==null && root.bias!=null && Math.abs(bb-root.bias)>=0.045;
root.bias=bb;
if(!root.valid || now<root.prev || now-root.prev>1 || !$prop('EngineIgnitionOn'))root.mode=0;
else if(tc!==root.tc || ab!==root.ab || moved){
 root.mode=moved?3:(ab!==root.ab?2:1);
 root.until=now+(pit?1.5:3.0);
}
root.valid=true;root.tc=tc;root.ab=ab;root.prev=now;
return root.mode===3 && now<root.until-.001;
