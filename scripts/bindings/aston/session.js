var mode=$prop('SessionTypeName');
if(mode==='Race')return '- RACE -';
if(mode==='Qualify' || mode==='Qualifying' || mode==='Lone Qualify' || mode==='Open Qualify')return '- QUALI -';
if(mode==='Warmup' || mode==='Warm Up')return '- WARM UP -';
if(mode==='Practice' || mode==='Testing' || mode==='Test')return '- PRACTICE -';
return '- GT3 -';
