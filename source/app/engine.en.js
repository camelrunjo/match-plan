// Football engine: pure functions, no DOM. Data: docs = {id: doc}; doc.t is p (player), m (match), o (opponent), pl (saved plan)
const POS={GK:'Goalkeeper',RB:'Right back',CB:'Centre back',LB:'Left back',DM:'Defensive midfielder',CM:'Central midfielder',AM:'Attacking midfielder',RW:'Right winger',LW:'Left winger',ST:'Striker'};
const LINE={GK:'GK',RB:'D',CB:'D',LB:'D',DM:'M',CM:'M',AM:'A',RW:'A',LW:'A',ST:'A'};
const REL={GK:{},RB:{LB:.8,CB:.8,RW:.78,DM:.7},LB:{RB:.8,CB:.8,LW:.78,DM:.7},CB:{DM:.8,RB:.8,LB:.8},DM:{CM:.9,CB:.76,AM:.68},CM:{DM:.9,AM:.88,RW:.66,LW:.66},AM:{CM:.88,RW:.84,LW:.84,ST:.8},RW:{LW:.9,AM:.84,ST:.8,RB:.72,CM:.7},LW:{RW:.9,AM:.84,ST:.8,LB:.72,CM:.7},ST:{RW:.8,LW:.8,AM:.8}};
const back4=[['GK',50,92],['RB',85,71],['CB',63,77],['CB',37,77],['LB',15,71]];
const FORM={
'4-3-3':{s:[...back4,['DM',50,59],['CM',74,47],['CM',26,47],['RW',83,22],['ST',50,13],['LW',17,22]],w:2,c:0,d:-1,fd:0,p:2,k:1},
'4-2-3-1':{s:[...back4,['DM',65,57],['DM',35,57],['RW',84,34],['AM',50,35],['LW',16,34],['ST',50,12]],w:1,c:1,d:0,fd:0,p:1,k:0},
'4-4-2':{s:[...back4,['RW',86,44],['CM',63,51],['CM',37,51],['LW',14,44],['ST',65,16],['ST',35,16]],w:1,c:-1,d:0,fd:1,p:0,k:1},
'3-5-2':{s:[['GK',50,92],['CB',77,76],['CB',50,78],['CB',23,76],['RB',88,49],['CM',68,43],['DM',50,59],['CM',32,43],['LB',12,49],['ST',65,15],['ST',35,15]],w:0,c:2,d:0,fd:-2,p:0,k:0},
'5-4-1':{s:[['GK',50,92],['RB',89,63],['CB',71,76],['CB',50,78],['CB',29,76],['LB',11,63],['RW',84,39],['CM',63,49],['CM',37,49],['LW',16,39],['ST',50,15]],w:-1,c:0,d:2,fd:2,p:-2,k:2}};
const MET={rating:['Match rating',.5,1,10],g:['Goals',.12,1],a:['Assists',.1,1],sot:['Shots on target',.4,1],kp:['Key passes',.5,1],tk:['Tackles won',.7,1],int:['Interceptions',.6,1],pp:['Pass accuracy',5,1],sp:['Save percentage',8,1],ga:['Goals conceded',.35,-1],card:['Cards',.15,-1]};
const W={GK:{rating:.35,sp:.35,ga:.15,pp:.15},CB:{rating:.3,tk:.2,int:.25,pp:.15,card:.1},FB:{rating:.3,tk:.2,int:.15,kp:.15,a:.1,pp:.1},DM:{rating:.3,tk:.25,int:.2,pp:.25},CM:{rating:.3,pp:.2,kp:.2,tk:.15,a:.1,g:.05},AM:{rating:.25,kp:.25,a:.2,g:.15,sot:.15},ST:{rating:.25,g:.35,sot:.2,a:.1,kp:.1}};
const WG=r=>r=='RB'||r=='LB'?'FB':r=='RW'||r=='LW'?'AM':r;
const ATT=['g','a','sot','kp'],DEFM=['tk','int','ga'];
const AX={r:'Their right side',l:'Their left side',c:'Through the centre',a:'High balls and set pieces',k:'Counter-attacks and pace',p:'Pressing'};
let SM=7;const setSM=m=>{SM=m||7}; // first month of the season: 7, or 1 for calendar-year leagues
const seasonName=y=>SM==1?String(y):y+'/'+String((y+1)%100).padStart(2,'0'),seasonOf=d=>{const y=+d.slice(0,4),m=+d.slice(5,7);return seasonName(m>=SM?y:y-1)};
const prevSeason=s=>seasonName(+s.slice(0,4)-1);
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const PER={5:'Last 5',10:'Last 10',20:'Last 20',cur:'This season',prev:'Last season',all:'All data'};
function inPeriod(ms,per,today){ // newest first
  const past=ms.filter(m=>m.d&&m.d<=today).sort((a,b)=>a.d<b.d?1:-1),cur=seasonOf(today);
  if(per=='all')return past;
  if(per=='cur')return past.filter(m=>seasonOf(m.d)==cur);
  if(per=='prev')return past.filter(m=>seasonOf(m.d)==prevSeason(cur));
  return past.slice(0,+per);
}
// Weighted per-90 numbers for each player. mult = optional resampling weights
function playerStats(players,ms,per,today,mult){
  const out={},cur=seasonOf(today),hs=per=='prev'?[prevSeason(cur)]:per=='cur'?[cur]:per=='all'?null:[];
  for(const p of players){
    const s={n90:0,min:0,app:0,rw:0,rs:0,d90:0,ga:0,sum:{g:0,a:0,sot:0,kp:0,tk:0,int:0,pc:0,pa:0,sv:0,card:0},raw:{g:0,a:0}};const seen={};
    ms.forEach((m,i)=>{const L=m.ls&&m.ls[p.id];if(!L||!(L.min>0))return;seen[seasonOf(m.d)]=1;
      const w=Math.pow(.96,i)*(mult?mult[i]:1),q=L.min/90;s.app++;s.min+=L.min;s.raw.g+=L.g||0;s.raw.a+=L.a||0;if(!w)return;
      s.n90+=w*q;if(L.rt){s.rw+=w*q;s.rs+=w*q*L.rt}
      s.sum.g+=w*(L.g||0);s.sum.a+=w*(L.a||0);s.sum.card+=w*((L.yc||0)+(L.rc||0)*3);s.ga+=w*(m.ga||0)*q;
      if(m.det){s.d90+=w*q;for(const k of['sot','kp','tk','int','pc','pa','sv'])s.sum[k]+=w*(L[k]||0);s.dga=(s.dga||0)+w*(m.ga||0)*q}
    });
    for(const sn in p.h||{}){if(seen[sn]||(hs&&!hs.includes(sn)))continue;const h=p.h[sn];if(!(h.min>0))continue;const w=sn==cur?.9:.6,q=h.min/90; // season totals entered by hand
      s.app+=h.app||0;s.min+=h.min;s.n90+=w*q;s.raw.g+=h.g||0;s.raw.a+=h.a||0;s.sum.g+=w*(h.g||0);s.sum.a+=w*(h.a||0);if(h.rt){s.rw+=w*q;s.rs+=w*q*h.rt}s.hist=1}
    const K=3,v={};v.rating=(s.rs+K*(p.base||6))/(s.rw+K);s.v=v;
    if(s.n90>0){v.g=s.sum.g/s.n90;v.a=s.sum.a/s.n90;v.card=s.sum.card/s.n90;if(p.pos=='GK')v.ga=s.ga/s.n90}
    if(s.d90>0){for(const k of['sot','kp','tk','int'])v[k]=s.sum[k]/s.d90;if(s.sum.pa>0)v.pp=100*s.sum.pc/s.sum.pa;if(p.pos=='GK'&&s.sum.sv+s.dga>0)v.sp=100*s.sum.sv/(s.sum.sv+s.dga)}
    out[p.id]=s}
  // compare with squad mates of the same line, pulled to the line average when minutes are few
  const pool={};
  for(const p of players){const l=LINE[p.pos],v=out[p.id].v;for(const k in v)((pool[l]=pool[l]||{})[k]=pool[l][k]||[]).push([v[k],k=='rating'?1:out[p.id].n90])}
  for(const l in pool)for(const k in pool[l]){const a=pool[l][k],W=a.reduce((s,x)=>s+x[1],0)||1,mu=a.reduce((s,x)=>s+x[0]*x[1],0)/W,sd=Math.sqrt(a.reduce((s,x)=>s+x[1]*(x[0]-mu)**2,0)/W);pool[l][k]=[mu,Math.max(sd,MET[k][1])]}
  for(const p of players){const s=out[p.id];s.z={};s.mu={};for(const k in s.v){const[mu,sd]=pool[LINE[p.pos]][k];const r=k=='rating'?1:s.n90/(s.n90+3);s.mu[k]=mu;s.z[k]=clamp((s.v[k]-mu)/sd*r,-2.2,2.2)*MET[k][2]}}
  return out;
}
function roleScore(p,s,role,style){
  const w=W[WG(role)];let t=0,sw=0;const parts=[];
  for(const k in w){if(!(k in s.z))continue;let x=w[k];if(style=='att'&&ATT.includes(k))x*=1.4;if(style=='def'&&DEFM.includes(k))x*=1.4;t+=x*s.z[k];sw+=x;parts.push([k,x*s.z[k]])}
  const level=(s.v.rating-6)*7; // keeps absolute quality comparable between lines
  return{v:clamp(55+(sw?t/sw:0)*14+level,5,99),parts:parts.sort((a,b)=>b[1]-a[1])};
}
const fit=(p,r)=>p.pos==r?1:(p.pos=='GK')!=(r=='GK')?0:(p.alt||[]).includes(r)?.95:REL[r][p.pos]||.5;
function oppAxes(o,per,today){
  const th={},wk={},ms=o?inPeriod(Object.values(o.ms||{}),per,today):[];
  const sum=f=>{const r={r:0,l:0,c:0,a:0,k:0};let n=0;ms.forEach(m=>{for(const k in r){const x=(m[f]||{})[k]||0;r[k]+=x;n+=x}});return[r,n]};
  const[sf,nf]=sum('s'),[sc,nc]=sum('c');
  const au=o&&o.au;for(const k in AX){let a=o&&o.th&&o.th[k]||3,b=o&&o.wk&&o.wk[k]||3;if(au&&au.th[k]&&!nf)a=(a*6+au.th[k]*au.nt)/(6+au.nt);if(au&&au.wk[k]&&!nc)b=(b*6+au.wk[k]*au.nk)/(6+au.nk);
    th[k]=k in sf&&nf?(a*6+(1+4*Math.min(1,sf[k]/nf/.4))*nf)/(6+nf):a;wk[k]=k in sc&&nc?(b*6+(1+4*Math.min(1,sc[k]/nc/.4))*nc)/(6+nc):b}
  const of=o&&(o.fk!==0)&&FORM[o.f]?o.f:'';return{th,wk,ms,nf,nc,sf,sc,of,opp:o&&of&&o.sq&&o.sq.length==11?{f:of,sq:o.sqf==of?o.sq:reseat(o.sq,of),str:o.str}:null,ostr:o&&o.str||plain(ms)};
}
/* ---- the opponent's own plan ---- */
const CMID=['DM','CM','AM'],roles=f=>FORM[f].s.map(s=>s[0]),cnt_=(f,a)=>roles(f).filter(r=>a.includes(r)).length,side=(f,x)=>FORM[f].s.filter(s=>s[0]!='GK'&&s[0]!='CB'&&(x?s[1]>75:s[1]<25)).length;
// A formation read from the starters' positions. Three at the back only when three are known centre backs: a full-back too many
// is usually one playing higher up. 'DF' and 'FW' are players whose exact place isn't known.
function guessForm(ps){const c=k=>ps.filter(p=>p==k).length,D=c('CB')+c('RB')+c('LB')+c('DF'),M=c('DM')+c('CM'),S=c('ST');if(ps.length<10||c('GK')!=1||D<2||D>6||c('FW')+c('DF')>4)return'';
  if(c('CB')>=3&&D!=4)return S>=2||M>=3&&S?'3-5-2':'5-4-1';return S>=2&&M<=3?'4-4-2':c('AM')>=1&&M<=2?'4-2-3-1':'4-3-3'}
// Attack and defence of every team from all results of its league: 1 is average, above 1 is better. Few matches pull it to 1.
function ratings(ms){const t={};let g=0;for(const m of ms){for(const[a,b,x,y]of[[m.h,m.a,m.s[0],m.s[1]],[m.a,m.h,m.s[1],m.s[0]]])(t[a]=t[a]||{a:1,d:1,r:[]}).r.push([b,x,y]);g+=m.s[0]+m.s[1]}const av=ms.length?g/ms.length/2:1.3,K=4;
  for(let i=0;i<25;i++){for(const k in t)t[k].na=(t[k].r.reduce((s,x)=>s+x[1],0)+K*av)/(t[k].r.reduce((s,x)=>s+av*t[x[0]].d,0)+K*av);for(const k in t)t[k].nd=(t[k].r.reduce((s,x)=>s+x[2],0)+K*av)/(t[k].r.reduce((s,x)=>s+av*t[x[0]].a,0)+K*av);for(const k in t){t[k].a=t[k].na;t[k].d=t[k].nd}}
  return{of:k=>t[k]?[t[k].a,1/t[k].d,t[k].r.length]:null,av}}
const plain=ms=>{const n=ms.length,s=k=>ms.reduce((a,m)=>a+(+m[k]||0),0),K=4,A=1.35;return n?[(s('gf')+K*A)/(n*A+K*A),(n*A+K*A)/(s('ga')+K*A),n]:null};
// points added to a player's mark so that two teams can be compared: a regular of a strong side is worth more than one of a weak side
const teamAdd=(str,role)=>{if(!str)return 0;const l=LINE[role],a=Math.log(str[0])*16,d=Math.log(str[1])*16;return clamp(l=='A'?a:l=='M'?(a+d)/2:d,-14,14)};
// Likely starters: who started lately, in the places of the usual formation
function likelyXI(players,ms,f,today){const last=inPeriod(ms,'all',today).filter(m=>Object.keys(m.ls||{}).length>6).slice(0,6);if(!last.length||!FORM[f])return null;
  const w={};last.forEach((m,i)=>{for(const k in m.ls)w[k]=(w[k]||0)+Math.pow(.8,i)*Math.min(1,m.ls[k].min/80)});const av=players.filter(p=>w[p.id]);if(av.length<11||!av.some(p=>p.pos=='GK'))return null;
  const c=FORM[f].s.map(([r])=>av.map(p=>{const q=fit(p,r);return q?-w[p.id]*(.35+.65*q):500})),st=playerStats(players,ms,'all',today),no={th:{r:3,l:3,c:3,a:3,k:3,p:3},wk:{r:3,l:3,c:3,a:3,k:3,p:3}};
  return hungarian(c).map((i,s)=>{const p=av[i],r=FORM[f].s[s][0];return{n:p.name,no:p.no||'',r,p:p.pos,v:Math.round(slotScore(p,st[p.id],r,no,'bal').v),...(p.u?{u:1}:{})}})}
// Where goals came from and where they were let in, by the side the scorer and the passer play on. gl: [for?, positions]
function sides(gl,n,str){const SH={r:.16,l:.145,c:.695},sd=p=>p[0]=='R'?'r':p[0]=='L'?'l':'c',flip={r:'l',l:'r',c:'c'},T={r:0,l:0,c:0},K={r:0,l:0,c:0};let nt=0,nk=0;if(n<3)return null;
  for(const[us,ps]of gl)ps.forEach((p,i)=>{if(!p)return;const w=i?.7:1;if(us){T[sd(p)]+=w;nt+=w}else{K[sd(p)]+=w;nk+=w}});
  const ix=(x,tot,s,g)=>+clamp(3+((x+4*SH[s])/(tot+4)/SH[s]*g-1)*1.6,1,5).toFixed(2),[a,d]=str||[1,1];
  return{th:Object.fromEntries(['r','l','c'].map(s=>[s,ix(T[s],nt,s,a)])),wk:Object.fromEntries(['r','l','c'].map(s=>[s,ix(K[flip[s]],nk,flip[s],1/d)])),nt:+nt.toFixed(1),nk:+nk.toFixed(1)}}
// The coach may set another formation for them: the same eleven take the new places
function reseat(sq,f){const ps=sq.map(q=>({pos:q.p||q.r})),c=FORM[f].s.map(([r])=>ps.map(p=>{const x=fit(p,r);return x?-x:500}));return hungarian(c).map((i,s)=>({...sq[i],r:FORM[f].s[s][0]}))}
// Who meets whom: each of our places against the nearest of theirs, their shape turned around
function meets(f,of){return FORM[f].s.map(([r,x,y])=>{if(r=='GK')return-1;let b=-1,bd=1e9;FORM[of].s.forEach(([q,u,v],j)=>{if(q=='GK')return;const A=LINE[r],B=LINE[q];if(A=='D'&&B=='D'||A=='A'&&B=='A')return;const d=(x-(100-u))**2+((y-(100-v))*.8)**2;if(d<bd){bd=d;b=j}});return b})}
// How much each place matters against this opponent: more where their best attacker or their weakest defender stands
function weights(f,ax){const o=ax.opp;if(!o)return null;const mv=o.sq.slice(1).reduce((a,x)=>a+x.v+teamAdd(o.str,x.r),0)/10;return meets(f,o.f).map((j,i)=>{if(j<0)return 1;const q=o.sq[j],v=q.v+teamAdd(o.str,q.r)-mv,l=LINE[FORM[f].s[i][0]];return 1+clamp((l=='A'?-v:v)/45,-.2,.25)})}
function duels(f,xi,sl,ax){const o=ax.opp;if(!o)return[];return meets(f,o.f).map((j,i)=>{if(j<0)return null;const q=o.sq[j],r=FORM[f].s[i][0],us=sl[i].v+teamAdd(ax.str,r),th=q.v+teamAdd(o.str,q.r);return{i,id:xi[i],r,q,us:Math.round(clamp(us,1,99)),th:Math.round(clamp(th,1,99)),e:us-th,k:LINE[r]=='A'?'at':LINE[q.r]=='A'?'de':'mi'}}).filter(Boolean)}
function shapePoints(f,ax){const of=ax.of;if(!of||!FORM[of])return[];const o=[],m=cnt_(f,CMID)-cnt_(of,CMID),s=cnt_(f,['CB'])-cnt_(of,['ST']),w=(side(f,1)-side(of,0)+side(f,0)-side(of,1))/2,p=cnt_(f,['ST'])-cnt_(of,['CB'])+1;
  const M=`${cnt_(f,CMID)} v ${cnt_(of,CMID)}`,L=x=>`<bdi dir="ltr">${x}</bdi>`;
  if(m)o.push([m*.9,m>0?`More men in midfield than ${L(of)}: ${M}`:`Fewer men in midfield than ${L(of)}: ${M}`]);
  const A=ax.opp?clamp(1+ax.opp.sq.filter(x=>x.r=='ST').reduce((a,x)=>a+x.v+teamAdd(ax.opp.str,'ST')-62,0)/cnt_(of,['ST'])/30,.6,1.6):1;
  if(s==1)o.push([.6*A,'A spare defender behind their strikers']);else if(s<1)o.push([-.8*A,'Two centre backs against two strikers, with no spare man']);else o.push([-.5,'More defenders than needed against one striker']);
  if(w)o.push([w*.7,w>0?`More men out wide than ${L(of)}`:`Fewer men out wide than ${L(of)}`]);if(p)o.push([p*.35,p>0?'Two strikers press their two centre backs':'One striker against three defenders']);return o}
function matchup(role,p,ax){
  const pc=(p.pace||3)-3,ar=(p.air||3)-3,{th,wk}=ax,o=[];const add=(v,t)=>{if(v)o.push([v,t])};
  if(role=='LB')add((th.r-3)*pc*1.2,'His pace against their dangerous right side');
  if(role=='RB')add((th.l-3)*pc*1.2,'His pace against their dangerous left side');
  if(role=='CB'){add((th.a-3)*ar*1.2,'His strength in the air against their high balls');add((th.k-3)*pc*.8,'His pace against their counter-attacks')}
  if(role=='RW')add((wk.l-3)*pc*1.2,'His pace against their weak left side');
  if(role=='LW')add((wk.r-3)*pc*1.2,'His pace against their weak right side');
  if(role=='ST'){add((wk.a-3)*ar*1.2,'His heading against a side weak in the air');add((wk.k-3)*pc*.8,'His pace behind a slow defence')}
  return o;
}
function slotScore(p,s,role,ax,style){const r=roleScore(p,s,role,style),mu=matchup(role,p,ax),f=fit(p,role);return{v:clamp(r.v*f+mu.reduce((a,x)=>a+x[0],0)-(p.st=='doubt'?8:0),0,99),parts:r.parts,mu,f}}
function hungarian(c){const n=c.length,m=c[0].length,u=Array(n+1).fill(0),v=Array(m+1).fill(0),p=Array(m+1).fill(0),way=Array(m+1).fill(0);
  for(let i=1;i<=n;i++){p[0]=i;let j0=0;const mv=Array(m+1).fill(1e9),us=Array(m+1).fill(false);
    do{us[j0]=true;const i0=p[j0];let d=1e9,j1=0;for(let j=1;j<=m;j++)if(!us[j]){const x=c[i0-1][j-1]-u[i0]-v[j];if(x<mv[j]){mv[j]=x;way[j]=j0}if(mv[j]<d){d=mv[j];j1=j}}
      for(let j=0;j<=m;j++)if(us[j]){u[p[j]]+=d;v[j]-=d}else mv[j]-=d;j0=j1}while(p[j0]);
    do{const j1=way[j0];p[j0]=p[j1];j0=j1}while(j0)}
  const r=Array(n);for(let j=1;j<=m;j++)if(p[j])r[p[j]-1]=j-1;return r}
function bestXI(f,av,st,ax,style){const w=weights(f,ax),c=FORM[f].s.map(([r],i)=>av.map(p=>{const q=fit(p,r);return q?-slotScore(p,st[p.id],r,ax,style).v*(w?w[i]:1):500}));return hungarian(c).map(i=>av[i].id)}
function formPoints(f,ax,style,ms){
  const T=FORM[f],{th,wk}=ax,o=[],h=x=>(x-3)/2*1.3,add=(v,t)=>o.push([v,t]);
  add(h(Math.max(th.r,th.l))*T.fd*.7,T.fd>0?'Closes the flanks, their main threat':'Leaves space on the flanks, where they are dangerous');
  add(h(th.c)*T.c,T.c>0?'Crowds the centre, where they are dangerous':'Fewer players in the centre, where they are dangerous');
  add(h(th.k)*T.d*.8,T.d>0?'Enough defenders against their counter-attacks':'Somewhat exposed to their counter-attacks');
  add(h(Math.max(wk.r,wk.l))*T.w,T.w>0?'Attacks the flanks, where they are weak':'Does not exploit their weak flanks');
  add(h(wk.c)*T.c*.8,T.c>0?'Extra players in their weak centre':'Does not exploit their weak centre');
  add(h(wk.p)*T.p*.8,T.p>0?'Allows a high press, and they make mistakes under pressure':'Does not allow a high press on them');
  add(h(wk.k)*T.k*.8,'Suits quick breaks behind their slow defence');
  const sp=shapePoints(f,ax);o.push(...sp);
  if(style=='bal'&&ax.str&&ax.ostr){const g=clamp((Math.log(ax.str[0]*ax.str[1])-Math.log(ax.ostr[0]*ax.ostr[1]))/1.1,-1,1);add(-g*T.d*.6+g*(T.w+T.p)*.25,g<0?(T.d>0?'Protects more against a side with stronger results':'Open against a side with stronger results'):(T.d>0?'Cautious against a side with weaker results':'Attacks a side with weaker results'))}
  if(style=='att')add(T.w*.7-T.d*1.2,T.d>0?'Cautious for your attacking approach':'Suits your attacking approach');if(style=='def')add(T.d*1.2-T.p*.4,T.d>0?'Suits your defensive approach':'Too open for your defensive approach');
  const pt=m=>m.gf>m.ga?3:m.gf==m.ga?1:0,u=ms.filter(m=>m.f==f);
  if(ms.length&&u.length){const avg=ms.reduce((a,m)=>a+pt(m),0)/ms.length,b=u.reduce((a,m)=>a+pt(m),0)/u.length;add((b-avg)*u.length/(u.length+6)*3+Math.min(1,u.length/8),`You averaged ${b.toFixed(1)} points per match with it (matches: ${u.length})`)}
  return{v:o.reduce((a,x)=>a+x[0],0),sp:sp.length?sp.reduce((a,x)=>a+x[0],0):null,why:o.filter(x=>Math.abs(x[0])>.35).sort((a,b)=>Math.abs(b[0])-Math.abs(a[0]))};
}
function rng(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function analyse({players,matches,opp,per,style,today,str}){
  const ms=inPeriod(matches,per,today),av=players.filter(p=>p.st!='out');
  if(av.length<11||!av.some(p=>p.pos=='GK'))return{need:Math.max(0,11-av.length),gk:av.some(p=>p.pos=='GK'),ms};
  const st=playerStats(players,ms,per,today),ax=Object.assign(oppAxes(opp,per,today),{str:str||plain(ms)}),by=Object.fromEntries(players.map(p=>[p.id,p]));
  const forms=Object.keys(FORM).map(f=>{const xi=bestXI(f,av,st,ax,style),q=xi.reduce((a,id,i)=>a+slotScore(by[id],st[id],FORM[f].s[i][0],ax,style).v,0)/11,fp=formPoints(f,ax,style,ms);return{f,xi,q,fp,v:q+fp.v}}).sort((a,b)=>b.v-a.v);
  // resample the matches many times: how often does each choice survive?
  const R=rng(7),N=ms.length>=3?40:0,cnt={},fc={};
  for(let k=0;k<N;k++){const mult=ms.map(()=>0);ms.forEach(()=>mult[Math.floor(R()*ms.length)]++);const s2=playerStats(players,ms,per,today,mult);for(const id of bestXI(forms[0].f,av,s2,ax,style))cnt[id]=(cnt[id]||0)+1}
  const stab=id=>N?(cnt[id]||0)/N:null,rl=ms.flatMap(m=>Object.values(m.ls||{})),rated=rl.length?rl.filter(l=>l.rt).length/rl.length:0,ms1=N?forms[0].xi.reduce((a,id)=>a+stab(id),0)/11:0,om=ax.ms.length;
  const conf=!rl.length?0:ms.length>=10&&om>=5&&rated>=.5&&ms1>=.8?2:ms.length>=5&&ms1>=.65?1:0;
  return{ms,st,ax,forms,by,av,stab,ms1,conf,om,N,rated};
}
// honest test on the club's own data: predict each rating using only the matches before it
function backtest(players,matches,today){
  const all=matches.filter(m=>m.d<=today).sort((a,b)=>a.d<b.d?-1:1),res={};
  for(const n of[5,10,20,999]){let e=0,c=0;for(let i=Math.min(8,all.length);i<all.length;i++)for(const p of players){const L=all[i].ls&&all[i].ls[p.id];if(!L||!L.rt)continue;let s=3*(p.base||6),w=3,k=0;
      for(let j=i-1;j>=0&&i-j<=n;j--){const x=all[j].ls&&all[j].ls[p.id];if(x&&x.rt){const q=Math.pow(.96,i-1-j)*(x.min/90);s+=q*x.rt;w+=q;k++}}if(k){e+=Math.abs(s/w-L.rt);c++}}
    res[n]={mae:c?e/c:null,c}}
  return res;
}
if(typeof module!='undefined')module.exports={analyse,backtest,FORM,playerStats,inPeriod,hungarian,guessForm,ratings,likelyXI,sides,duels,meets,weights,shapePoints,seasonOf,prevSeason,bestXI,slotScore};
