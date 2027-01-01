// Free tools: the bench counter, two phones on one match, and OpenLigaDB (open data, ODbL, no key).
function manStat(L,now=Date.now()){
  const c={us:{sh:0,sot:0,co:0},op:{sh:0,sot:0,co:0}};let n=0,first=999;
  for(const e of L.ev){if(e.k=='st'){n++;first=Math.min(first,e.m);c[e.w][e.c]++;if(e.c=='sot')c[e.w].sh++}}
  const p=L.po||{us:0,op:0},x={us:p.us,op:p.op};if(p.cur&&L.run)x[p.cur]+=Math.max(0,now-p.t)/1000;const T=x.us+x.op;
  if(!n&&T<1)return null;
  for(const e of L.ev)if(e.k=='gf'||e.k=='ga'){const w=e.k=='gf'?'us':'op';c[w].sh++;c[w].sot++}
  const o={us:{},op:{},man:1,early:first<=10};if(n)for(const w of['us','op'])o[w]={...c[w]};
  if(T>=120){o.us.pos=Math.round(x.us/T*100);o.op.pos=100-o.us.pos}
  return n||T>=120?o:null;
}
// two phones on the same account: keep everything both recorded, minus what either removed
function mergeLive(a,b){
  if(!a||!b)return a||b;if(a.sid!=b.sid)return(a.sid||'')>(b.sid||'')?a:b;
  const[ol,nw]=(a.up||0)<(b.up||0)||(a.up||0)==(b.up||0)&&JSON.stringify(a)<JSON.stringify(b)?[a,b]:[b,a];const gone={...a.del,...b.del},m={};for(const e of[...ol.ev,...nw.ev])if(e.u&&!gone[e.u])m[e.u]={...m[e.u],...e};
  const ev=Object.values(m).sort((x,y)=>x.ts-y.ts||(x.u<y.u?-1:1)),ck=(a.ct||0)>=(b.ct||0)?a:b,po=((a.po?.t||0)>=(b.po?.t||0)?a:b).po;
  const o={...ol,...nw,ev,per:ck.per,base:ck.base,run:ck.run,ct:ck.ct,no:{...ol.no,...nw.no}};if(Object.keys(gone).length)o.del=gone;if(po)o.po=po;return o;
}
const stable=x=>x&&typeof x=='object'?Array.isArray(x)?'['+x.map(stable).join()+']':'{'+Object.keys(x).sort().filter(k=>x[k]!==undefined).map(k=>k+':'+stable(x[k])).join()+'}':JSON.stringify(x);
const TEAMKEY=['bayern','bremen','leverkusen','frankfurt','augsburg','mainz','köln','elversberg','hamburg','leipzig','dortmund','freiburg','stuttgart','union','hoffenheim','schalke','gladbach','paderborn','wolfsburg','heidenheim','pauli'];
const teamKey=n=>TEAMKEY.find(k=>String(n).toLowerCase().includes(k))||String(n).toLowerCase();
const OL='https://api.openligadb.de/getmatchdata/';
function olFinal(m){const r=m.matchResults||[],x=r.find(z=>z.resultTypeID==2)||[...r].sort((a,b)=>b.pointsTeam1+b.pointsTeam2-a.pointsTeam1-a.pointsTeam2)[0];return x?[x.pointsTeam1,x.pointsTeam2]:null}
function olFixture(m,by){ // same shape as API-Football, so the rest of the app needs nothing special
  const h=by[teamKey(m.team1.teamName)],a=by[teamKey(m.team2.teamName)],T=(t,o)=>({id:t?.id??o.teamName,name:t?.name||o.teamName}),H=T(h,m.team1),A=T(a,m.team2),k=Date.parse(m.matchDateTimeUTC),started=Date.now()>=k;
  let p=[0,0];const ev=[...(m.goals||[])].sort((x,y)=>x.scoreTeam1+x.scoreTeam2-y.scoreTeam1-y.scoreTeam2).map(g=>{const home=g.scoreTeam1>p[0];p=[g.scoreTeam1,g.scoreTeam2];return{time:{elapsed:g.matchMinute||1},team:{id:(home?H:A).id},player:{id:null,name:g.goalGetterName||''},type:'Goal',detail:'Normal Goal'}});
  const s=m.matchIsFinished?olFinal(m)||p:p;return{fixture:{id:m.matchID,date:m.matchDateTimeUTC,status:{short:m.matchIsFinished?'FT':started?'LIVE':'NS',elapsed:ev.length?ev[ev.length-1].time.elapsed:1}},teams:{home:H,away:A},goals:{home:started?s[0]:null,away:started?s[1]:null},events:ev}}
async function olGet(p){const c=new AbortController(),x=setTimeout(()=>c.abort(),9000);try{const r=await fetch(OL+p,{signal:c.signal});if(!r.ok)throw 0;return await r.json()}catch{throw Error(t('مصدر OpenLigaDB لا يستجيب الآن.','OpenLigaDB is not responding right now.'))}finally{clearTimeout(x)}}
const olSeason=()=>{const d=new Date();return d.getMonth()>=6?d.getFullYear():d.getFullYear()-1};
function makeFree(){const by=async()=>{const l=await makeOpen().teams('de');return Object.fromEntries(l.map(x=>[teamKey(packs.de.by[x.id].en),x]))};
  return{async call(_,q){const B=await by();if(q.ids){const m=await olGet(q.ids);return[olFixture(Array.isArray(m)?m[0]:m,B)]}return(await olGet('bl1/'+olSeason())).map(m=>olFixture(m,B)).filter(f=>f.teams.home.id==q.team||f.teams.away.id==q.team)}}}
// this season's German results, newer than the file that ships with the app
async function freshDe(P){const by={};P.teams.forEach(x=>by[teamKey(x.en)]=x);const l=await olGet('bl1/'+olSeason());if(!Array.isArray(l)||l.length<200)return;
  const add=n=>{const k=teamKey(n);if(!by[k]){by[k]={id:900+P.teams.length,en:n,ar:n,x:1,p:[]};P.teams.push(by[k])}return by[k].id};
  P.m=[...P.m.filter(m=>m.L),...l.map(m=>{const s=m.matchIsFinished?olFinal(m):null,d=new Date(m.matchDateTimeUTC);return{i:'ol'+m.matchID,d:d.toLocaleDateString('en-CA'),h:add(m.team1.teamName),a:add(m.team2.teamName),...(s?{s}:{})}})].sort((a,b)=>a.d<b.d?-1:1);P.fresh=1}
if(typeof module!='undefined')module.exports={manStat,mergeLive,olFixture};
