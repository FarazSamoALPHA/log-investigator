
let groups=[];
function show(d){
  groups=d.groups;$('ai').textContent='';
  stats([['Errors',d.errors],['Error groups',groups.length],['Top error count',groups[0]?.count??0]]);
  bars('chart',d.timeline.filter(t=>t.count).map(t=>[t.time.slice(5,16),t.count]));
  table('results',groups,['example','count','first_seen']);
}
async function load(){show(await call('/demo'));}
async function upload(){
  if(!$('file').files[0]){$('msg').textContent='File chunein';return;}
  const f=new FormData();f.append('file',$('file').files[0]);show(await call('/analyze',{method:'POST',body:f}));
}
async function explain(){$('ai').textContent=(await post('/explain',groups)).text;}
load();
