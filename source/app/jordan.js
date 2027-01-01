// API-Football -> app records. Pure mapping, then the import steps.
const NEARF={'4-1-4-1':'4-3-3','4-3-2-1':'4-3-3','4-4-1-1':'4-2-3-1','4-5-1':'4-2-3-1','4-3-1-2':'4-4-2','4-1-3-2':'4-4-2','4-2-2-2':'4-4-2','4-2-4':'4-4-2'};
const nearF=f=>!f?'':FORM[f]?f:NEARF[f]||(f[0]=='3'||f[0]=='5'?'3-5-2':'4-3-3');
const AR={wehdat:'الوحدات',wihdat:'الوحدات',faisaly:'الفيصلي',faisali:'الفيصلي',hussein:'الحسين إربد',ramtha:'الرمثا',ordon:'شباب الأردن',salt:'السلط',jazeera:'الجزيرة',baqa:'البقعة',buqaa:'البقعة',ahli:'الأهلي',arabi:'العربي',sarhan:'مغير السرحان',maan:'معان',sareeh:'الصريح',aqaba:'شباب العقبة',jalil:'الجليل',sahab:'سحاب'};
let ARN=false;const arName=n=>{if(!ARN)return n;const k=String(n).toLowerCase().replace(/[^a-z]/g,'');for(const x in AR)if(k.includes(x))return AR[x];return n};
const P0={Goalkeeper:'GK',Defender:'CB',Midfielder:'CM',Attacker:'ST',G:'GK',D:'CB',M:'CM',F:'ST'};
const done=f=>['FT','AET','PEN'].includes(f.fixture.status.short);
const jDay=s=>{const p=new Intl.DateTimeFormat('en-CA',{year:'numeric',month:'2-digit',day:'2-digit'});return p.format(new Date(s))};
function mapFixture(f,team){
  const home=f.teams.home.id==team,L=(f.lineups||[]).find(x=>x.team.id==team),full=f.fixture.status.short=='FT'?90:120,ls={},seen={},on={};
  const line=id=>ls['ap'+id]=ls['ap'+id]||{min:0,rt:0,g:0,a:0,yc:0,rc:0};
  if(L){
    for(const{player:p}of L.startXI||[]){if(!p.id)continue;on[p.id]=0;line(p.id);seen[p.id]=p}
    for(const{player:p}of L.substitutes||[])if(p.id)seen[p.id]=p;
    const off=(id,t)=>{line(id).min+=Math.max(1,t-on[id]);delete on[id]},t=e=>Math.min(full,e.time.elapsed||0);
    for(const e of(f.events||[]).filter(e=>e.team.id==team).sort((a,b)=>(a.time.elapsed-b.time.elapsed)||((a.time.extra||0)-(b.time.extra||0)))){
      const a=e.player?.id,b=e.assist?.id,ty=String(e.type).toLowerCase(),de=String(e.detail);
      if(ty=='subst'){const out=a in on?a:b in on?b:null,inn=out==a?b:a;if(out!=null){off(out,t(e));if(inn){on[inn]=t(e);line(inn)}}}
      else if(ty=='card'&&a&&seen[a]){if(/yellow/i.test(de)&&!/second/i.test(de))line(a).yc++;if(/red|second/i.test(de)){line(a).rc=1;if(a in on)off(a,t(e))}}
      else if(ty=='goal'&&!/own|missed/i.test(de)&&!/shootout/i.test(e.comments||'')){if(a&&seen[a])line(a).g++;if(b&&seen[b])line(b).a++}
    }
    for(const id in on)line(id).min+=Math.max(1,full-on[id]);
    for(const k in ls)if(!ls[k].min)delete ls[k];
  }
  let det=false;const S=(f.players||[]).find(x=>x.team.id==team); // only when the provider has player statistics
  for(const x of S?.players||[]){const s=x.statistics?.[0],l=ls['ap'+x.player.id];if(!s||!l)continue;if(+s.games?.rating)l.rt=+(+s.games.rating).toFixed(1);if(s.passes?.total!=null||s.tackles?.total!=null)det=true;l.sot=s.shots?.on||0;l.kp=s.passes?.key||0;l.tk=s.tackles?.total||0;l.int=s.tackles?.interceptions||0;l.sv=s.goals?.saves||0}
  const opp=home?f.teams.away:f.teams.home;
  return{m:{t:'m',id:'am'+f.fixture.id,src:'api',d:jDay(f.fixture.date),vs:arName(opp.name),home,gf:(home?f.goals.home:f.goals.away)||0,ga:(home?f.goals.away:f.goals.home)||0,f:nearF(L?.formation),det,ls},seen};
}
const GB={England:'إنجلترا',Scotland:'اسكتلندا',Wales:'ويلز','Northern-Ireland':'أيرلندا الشمالية'};
const ctry=c=>{if(GB[c.name])return GB[c.name];try{return new Intl.DisplayNames('ar',{type:'region'}).of(c.code)||c.name}catch{return c.name}};
const covT=c=>c.statistics_players?'إحصائيات كاملة':c.lineups?'نتائج وتشكيلات':'نتائج فقط';
function makeAPI(code){
  const call=async(path,q)=>{let r;try{r=await fetch('/api/'+path+'?'+new URLSearchParams(q),{headers:{'x-code':encodeURIComponent(code)}})}catch{throw Error('تعذر الاتصال. تحقق من الإنترنت.')}
    if(r.status==401)throw Error('رمز الدخول غير صحيح.');if(r.status==500)throw Error('مفتاح المزود غير مضاف في الخادم.');
    let j;try{j=await r.json()}catch{throw Error('رد غير مفهوم من المزود. حاول بعد قليل.')}
    const e=j.errors&&Object.entries(j.errors);if(e&&e.length){const t=e.flat().join(' ');throw Error(/plan|season/i.test(t)?'اشتراكك لدى المزود لا يشمل هذا الموسم.':/rate|limit|request/i.test(t)?'بلغت حد الطلبات لدى المزود. حاول لاحقًا.':/token|key/i.test(t)?'مفتاح المزود غير صحيح.':'رفض المزود الطلب: '+t)}
    if(!r.ok)throw Error('المزود لا يستجيب الآن. حاول بعد قليل.');return j.response||[]};
  const api={call,
    async countries(){return(await call('countries',{})).filter(c=>c.code).map(c=>({id:c.name,name:ctry(c)})).sort((a,b)=>a.name.localeCompare(b.name,'ar'))},
    async leagues(country){return(await call('leagues',{country})).filter(x=>x.league.type=='League'&&x.seasons?.length).map(x=>{const s=[...x.seasons].sort((a,b)=>b.year-a.year),c=s.find(z=>z.current)||s[0],mo=+String(c.start||'').slice(5,7)||7;
      return{id:x.league.id,name:x.league.name,cur:c.year,prev:s.find(z=>z.year==c.year-1)?.year,sm:mo>=6?7:1,cov:c.coverage?.fixtures||{}}})},
    async teams(l,s){return(await call('teams',{league:l,season:s})).map(x=>({id:x.team.id,name:arName(x.team.name)}))},
    async fixtures(l,team){const o=[],miss=[];for(const s of[l.cur,l.prev])if(s)try{o.push(...await call('fixtures',{league:l.id,season:s,team}))}catch(e){if(!/لا يشمل/.test(e.message))throw e;miss.push(s)}if(!o.length&&miss.length)throw Error('اشتراكك لدى المزود لا يشمل الموسم الحالي أو الماضي.');return{all:o.sort((a,b)=>a.fixture.date<b.fixture.date?1:-1),miss}},
    async full(ids,on){const o=[];for(let i=0;i<ids.length;i+=20){on?.(i,ids.length);o.push(...await call('fixtures',{ids:ids.slice(i,i+20).join('-')}))}return o},
    async squad(team){return(await call('players/squads',{team}))[0]?.players||[]}};
  return api;
}
// Open data packs that ship with the page (openfootball + Reep, both CC0), served through the same calls as makeAPI
const PACKS=[{id:'wc',name:'منتخبات كأس العالم 2026'},{id:'jo',name:'الدوري الأردني'},{id:'sa',name:'الدوري السعودي'},{id:'ua',name:'الدوري الإماراتي'},{id:'qa',name:'الدوري القطري'},{id:'kw',name:'الدوري الكويتي'},{id:'en',name:'الدوري الإنجليزي'},{id:'es',name:'الدوري الإسباني'},{id:'it',name:'الدوري الإيطالي'},{id:'de',name:'الدوري الألماني'},{id:'l1',name:'الدوري الفرنسي'},{id:'at',name:'الدوري النمساوي'},{id:'tr',name:'الدوري التركي'}],packs={};
const FDAT="2027-01-01",FDL=[["ksa","\u062f\u0648\u0631\u064a \u0631\u0648\u0634\u0646 \u0627\u0644\u0633\u0639\u0648\u062f\u064a","Saudi Pro League",18,146,93],["jor","\u0627\u0644\u062f\u0648\u0631\u064a \u0627\u0644\u0623\u0631\u062f\u0646\u064a \u0644\u0644\u0645\u062d\u062a\u0631\u0641\u064a\u0646","Jordanian Pro League",10,1,0],["uae","\u062f\u0648\u0631\u064a \u0623\u062f\u0646\u0648\u0643 \u0644\u0644\u0645\u062d\u062a\u0631\u0641\u064a\u0646","UAE Pro League",14,71,66],["qat","\u062f\u0648\u0631\u064a \u0646\u062c\u0648\u0645 \u0642\u0637\u0631","Qatar Stars League",12,69,62],["kuw","\u0627\u0644\u062f\u0648\u0631\u064a \u0627\u0644\u0643\u0648\u064a\u062a\u064a","Kuwaiti Premier League",6,11,1],["bhr","\u0627\u0644\u062f\u0648\u0631\u064a \u0627\u0644\u0628\u062d\u0631\u064a\u0646\u064a","Bahraini Premier League",4,0,0],["omn","\u062f\u0648\u0631\u064a \u0639\u064f\u0645\u0627\u0646","Oman Professional League",4,2,0],["irq","\u062f\u0648\u0631\u064a \u0646\u062c\u0648\u0645 \u0627\u0644\u0639\u0631\u0627\u0642","Iraq Stars League",20,170,1],["egy","\u0627\u0644\u062f\u0648\u0631\u064a \u0627\u0644\u0645\u0635\u0631\u064a \u0627\u0644\u0645\u0645\u062a\u0627\u0632","Egyptian Premier League",21,125,102],["mar","\u0627\u0644\u0628\u0637\u0648\u0644\u0629 \u0627\u0644\u0627\u062d\u062a\u0631\u0627\u0641\u064a\u0629 \u0627\u0644\u0645\u063a\u0631\u0628\u064a\u0629","Botola Pro (Morocco)",16,103,74],["alg","\u0627\u0644\u0631\u0627\u0628\u0637\u0629 \u0627\u0644\u0645\u062d\u062a\u0631\u0641\u0629 \u0627\u0644\u062c\u0632\u0627\u0626\u0631\u064a\u0629","Algerian Ligue 1",16,103,23],["tun","\u0627\u0644\u0631\u0627\u0628\u0637\u0629 \u0627\u0644\u0645\u062d\u062a\u0631\u0641\u0629 \u0627\u0644\u062a\u0648\u0646\u0633\u064a\u0629","Tunisian Ligue 1",16,95,0],["nat","\u0627\u0644\u0645\u0646\u062a\u062e\u0628\u0627\u062a \u0627\u0644\u0639\u0631\u0628\u064a\u0629","Arab national teams",19,0,0]];
const isFD=c=>!window.FP&&/^f[a-z]{3}$/.test(c||''),FDON=!window.FREE&&!window.HOSTED;if(FDON){FDL.splice(FDL.findIndex(x=>x[0]=='jor'),1);for(const k of['sa','ua','qa','kw'])PACKS.splice(PACKS.findIndex(x=>x.id==k),1)}if(FDON)PACKS.unshift(...FDL.map(x=>({id:'f'+x[0],name:document.documentElement.lang=='en'?x[2]:x[1]})));
function makeOpen(){
  const nm=t=>document.documentElement.lang=='en'?t.en:t.ar;
  const load=async id=>{if(packs[id])return packs[id];let r;try{if(window.FREE)packs[id]=JSON.parse(document.getElementById('pack-'+id).textContent);else{r=await fetch('packs/'+id+'.json');if(!r.ok)throw 0;packs[id]=await r.json()}}catch{throw Error('تعذر تحميل البيانات. تحقق من الإنترنت.')}if(window.FREE&&id=='de')try{await freshDe(packs[id])}catch{}if((isFD(id)||/^(jo|sa|ua|qa|kw)$/.test(id))&&document.documentElement.lang=='en')packs[id].teams.forEach(t=>t.p.forEach(p=>{p[1]=p[6]||p[1]}));packs[id].by=Object.fromEntries(packs[id].teams.map(t=>[t.id,t]));return packs[id]};
  const fx=(D,m)=>{const P=t=>Object.fromEntries((D.by[t].p||[]).map(p=>[p[0],{id:p[0],name:p[1],number:p[2],pos:p[3],u:p[8]?1:0}])),H=[m.h,m.a],f={fixture:{id:m.i,date:m.d+'T12:00:00',status:{short:m.s?(m.et?'AET':'FT'):'NS'}},teams:{home:{id:m.h,name:nm(D.by[m.h])},away:{id:m.a,name:nm(D.by[m.a])}},goals:{home:m.s?.[0],away:m.s?.[1]}};
    if(m.L){const W=H.map(P),N={};W.forEach(w=>{for(const i in w)N[i]=w[i].name});f.lineups=m.L.map((l,i)=>({team:{id:H[i]},formation:l.f,startXI:l.s.map(x=>({player:W[i][x]})),substitutes:l.u.map(x=>({player:W[i][x[0]]}))}));
      f.events=[...m.g.map(g=>({time:{elapsed:g[2]},team:{id:H[g[0]]},player:{id:g[1],name:N[g[1]]},type:'Goal',detail:g[3]?'Own Goal':'Normal Goal'})),...m.L.flatMap((l,i)=>[...l.u.map(u=>({time:{elapsed:u[2]},team:{id:H[i]},player:{id:u[0],name:N[u[0]]},assist:{id:u[1],name:N[u[1]]},type:'subst'})),...l.b.map(b=>({time:{elapsed:b[2]},team:{id:H[i]},player:{id:b[0]},type:'Card',detail:b[1]=='R'?'Red Card':'Yellow Card'}))])]}
    if(f.events)m.g.forEach((g,i)=>{if(g[4])f.events[i].assist={id:g[4]}});return f};
  let cur;return{
    async countries(){return PACKS},
    async leagues(id){return[{id,name:PACKS.find(p=>p.id==id).name,cur:0,sm:id=='wc'?1:7,cov:{lineups:true}}]},
    async teams(id){const D=cur=await load(id);return D.teams.map(t=>({id:t.id,name:nm(t),x:t.x,y:t.y}))},
    async fixtures(l,T){const D=cur=await load(l.id);return{all:D.m.filter(m=>m.h==T||m.a==T).map(m=>fx(D,m)).reverse(),miss:[]}},
    async full(ids){return cur.m.filter(m=>ids.includes(m.i)).map(m=>fx(cur,m)).reverse()},
    async str(T){cur.rt=cur.rt||ratings(cur.m.filter(m=>m.s));return cur.rt.of(T)},
    async squad(T){return cur.by[T].p.map(p=>({id:p[0],name:p[1],number:p[2],position:p[3]||'M',base:p[4],alt:p[7]||[],u:p[8]?1:0}))}};
}
if(typeof module!='undefined')module.exports={mapFixture,nearF,arName};
