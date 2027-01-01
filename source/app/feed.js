// Live feed: turns one API-Football fixture into match events. Pure functions, both languages through t().
const LIVE_ST=['LIVE','1H','HT','2H','ET','BT','P','INT','SUSP'],OVER=['FT','AET','PEN','ABD','CANC','AWD','WO','PST'];
function feedEvents(f,T){
  const o=[],cnt={gf:0,ga:0},seen={};
  for(const e of f.events||[]){const us=e.team?.id==T,ty=String(e.type).toLowerCase(),de=String(e.detail),m=Math.max(1,Math.min(120,e.time?.elapsed||1)),p=e.player?.id,a=e.assist?.id;let x=null;
    if(ty=='goal'&&!/missed|own/i.test(de)&&!/shootout/i.test(e.comments||'')){x=us?{k:'gf',...(p?{p:'ap'+p}:{}),...(a?{a:'ap'+a}:{})}:{k:'ga'};cnt[x.k]++;if(!us)x.who=e.player?.name||''}
    else if(ty=='card'){const red=/red|second/i.test(de);x=us?p?{k:red?'rc':'yc',p:'ap'+p}:null:red?{k:'orc',who:e.player?.name||''}:null}
    else if(ty=='subst')x=us?p&&a?{k:'sub',ids:['ap'+p,'ap'+a]}:null:{k:'os',who:e.player?.name||'',who2:e.assist?.name||''};
    if(x){let key=[x.k,p||'',a||'',e.time?.elapsed].join('_');if(seen[key]){if(x.k!='gf'&&x.k!='ga')continue;key+='_'+(++seen[key])}else seen[key]=1;o.push({...x,m,x:key})}}
  // the score is the authority: goals without details (own goals, late reports) still count
  const home=f.teams.home.id==T,g={gf:(home?f.goals.home:f.goals.away)||0,ga:(home?f.goals.away:f.goals.home)||0},now=Math.max(1,Math.min(120,f.fixture.status.elapsed||1));
  for(const k of['gf','ga'])for(let i=cnt[k];i<g[k];i++)o.push({k,m:now,x:k+'#'+(i+1),q:1});
  return o;
}
function feedStats(f,T){const r={},S=f.statistics||[],n=v=>v==null?null:parseFloat(v);for(const t of S){const z=Object.fromEntries((t.statistics||[]).map(x=>[x.type,n(x.value)]));r[t.team.id==T?'us':'op']={pos:z['Ball Possession'],sh:z['Total Shots'],sot:z['Shots on Goal'],co:z['Corner Kicks'],pa:z['Passes %'],fo:z['Fouls']}}return r.us&&r.op&&(r.us.pos!=null||r.us.sh!=null)?r:null}
// merge into the saved match: manual entries stay, a feed copy of a manual entry is not counted twice, cancelled goals disappear
function mergeFeed(L,f,T){
  const fe=feedEvents(f,T),by=Object.fromEntries(fe.map(e=>[e.x,e])),used={},ev=[];
  for(const e of L.ev){
    if(e.x){if(by[e.x]){used[e.x]=1;const n=by[e.x];ev.push(e.k=='sub'?e:{...e,...(n.p?{p:n.p}:{}),...(n.a?{a:n.a}:{}),m:e.q?e.m:n.m})}else if(e.man)ev.push((({x,...r})=>r)(e));continue}
    const h=fe.find(n=>!used[n.x]&&!L.ev.some(z=>z.x==n.x)&&n.k==e.k&&Math.abs(n.m-e.m)<=6&&(n.k=='sub'?n.ids.includes(e.i)&&n.ids.includes(e.o):!n.p||!e.p||n.p==e.p));
    if(h){used[h.x]=1;ev.push({...e,x:h.x,man:1,...(h.p&&!e.p?{p:h.p}:{}),...(h.a&&!e.a?{a:h.a}:{})})}else ev.push(e)}
  // a goal that first came without details gets them later: keep its place
  for(const n of fe){if(used[n.x])continue;let e=n;
    if(n.k=='sub'){const s=liveState({...L,ev}),[p,q]=n.ids,o=p in s.on?p:q in s.on?q:null,i=o==p?q:p;if(!o||i in s.on||s.out[i])continue;e={k:'sub',o,i,m:n.m,x:n.x,...(f.fixture.status.short=='HT'?{ht:1}:{})}}
    ev.push(e)}
  const st=f.fixture.status.short,el=f.fixture.status.elapsed||0,per=({'1H':1,HT:'ht','2H':2,ET:el>105?4:3,BT:3,P:4})[st],o={...L,ev,st};
  if(per&&!L.spd){const lm=liveMin(L).raw,cap=CAP[per]||45;if(per!=L.per)Object.assign(o,{per,base:per=='ht'?45:Math.max(el,{1:0,2:45,3:90,4:105}[per]),run:per=='ht'||st=='BT'||st=='P'?null:Date.now()});else if(per!='ht'&&el<cap&&Math.abs(lm-el-.5)>1.6)Object.assign(o,{base:el+.3,run:Date.now()})}
  if(['FT','AET','PEN'].includes(st)&&!L.spd)Object.assign(o,st=='FT'?{per:2,base:90,run:null}:{per:4,base:120,run:null});
  const q=feedStats(f,T);if(q)o.stat=q;return o;
}
// what the live numbers say, as notes with their evidence
function statNotes(q,m,s){
  const o={};if(!q||m<20)return o;const u=q.us,p=q.op,d=s.gf-s.ga,v=x=>x??0;
  if(p.sot!=null&&v(p.sot)-v(u.sot)>=4)o.deep=t(`تسديداتهم على المرمى ${p.sot} مقابل ${v(u.sot)} لنا.`,`They have ${p.sot} shots on target to our ${v(u.sot)}.`);
  if(u.pos!=null&&u.pos<=38&&d<=0)o.c=t(`استحواذنا ${u.pos}% فقط.`,`We have only ${u.pos}% possession.`);
  if(u.sh!=null&&m>=35&&u.sh<=3&&d<=0&&(!q.man||q.early))o.nc=t(`تسديداتنا كلها ${u.sh} حتى الدقيقة ${m}.`,`Our total shots after ${m} minutes: ${u.sh}.`);
  if(u.sot!=null&&u.sot>=5&&s.gf==0)o.ms=t(`سددنا ${u.sot} كرات على المرمى بلا هدف.`,`We have ${u.sot} shots on target and no goal.`);
  if(p.co!=null&&p.co>=6&&p.co-v(u.co)>=3)o.a=t(`لديهم ${p.co} ركنيات.`,`They have had ${p.co} corners.`);
  return o;
}
// replay of a finished match as if it were live: only what was known at that minute
function cutFixture(f,m,per){const ev=(f.events||[]).filter(e=>e.time.elapsed<=m),g=x=>ev.filter(e=>e.type=='Goal'&&(e.team.id==x)).length;return{...f,events:ev,goals:{home:g(f.teams.home.id),away:g(f.teams.away.id)},fixture:{...f.fixture,status:{short:per=='ht'?'HT':m>45?'2H':'1H',elapsed:m}}}}
if(typeof module!='undefined')module.exports={feedEvents,mergeFeed,feedStats,statNotes,cutFixture};
