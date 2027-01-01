// how the formation reading and the strength ratings behave on the real leagues
const fs=require('fs'),vm=require('vm');globalThis.window=globalThis;globalThis.document={documentElement:{lang:'en'}};
vm.runInThisContext(fs.readFileSync('app/engine.js','utf8').replace(/^if\(typeof module.*$/m,'')+';globalThis.E={guessForm,ratings}');
for(const k of['fksa','fuae','fqat','fegy','fmar']){const d=JSON.parse(fs.readFileSync('app/packs/'+k+'.json')),P={};d.teams.forEach(t=>t.p.forEach(p=>P[p[0]]=p[8]&&p[3]!='GK'?(p[3]=='ST'?'FW':p[3]=='CB'?'DF':p[3]):p[3]));const C={},T={};
 for(const m of d.m)if(m.L)m.L.forEach((l,i)=>{const f=E.guessForm(l.s.map(x=>P[x]));C[f||'?']=(C[f||'?']||0)+1;const t=d.teams.find(t=>t.id==(i?m.a:m.h)).en;(T[t]=T[t]||{})[f||'?']=(T[t][f||'?']||0)+1});
 console.log(k,JSON.stringify(C));if(k=='fksa')for(const t in T)console.log('  ',t,JSON.stringify(T[t]));
 // strength: read from the matches before each date only, then tried on the next ones
 const ms=d.m.filter(m=>m.s);let ok=0,n=0,home=0,ll=0,lb=0;for(let i=Math.floor(ms.length*.5);i<ms.length;i++){const past=ms.filter(m=>m.d<ms[i].d),R=E.ratings(past),h=R.of(ms[i].h),a=R.of(ms[i].a);if(!h||!a)continue;const x=Math.sign(ms[i].s[0]-ms[i].s[1]);if(!x)continue;const g=Math.log(h[0]*h[1])-Math.log(a[0]*a[1])+.2;n++;ok+=Math.sign(g)==x;home+=x>0}
 console.log('  decided matches',n,'stronger side won',Math.round(100*ok/n)+'%','home side won',Math.round(100*home/n)+'%')}
