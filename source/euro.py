# This season's squads of the English, German and Austrian clubs, over last season's matches. Run after pack.py, and after each transfer window.
# data: euro.json, made by fanpulse/tools/euro.mjs in Saudi-N from Wikipedia (CC BY-SA 4.0). Players who left a club are gone from its line-ups too.
import json,sys
E=json.load(open(sys.argv[1] if len(sys.argv)>1 else '../../saudi-n/fanpulse/public/squads/euro.json'))
for lg,L in E['t'].items():
    if lg not in('en','de','at'):continue   # Turkey: turkey.py
    f=f'app/packs/{lg}.json';P=json.load(open(f));T={t['id']:t for t in P['teams']}
    for t in L:
        o=T.get(t['id'])
        if o:assert o['en']==t['en'],(lg,o['en'],t['en']);o['p']=t['p'];o.pop('x',None);t.get('off') and o.update(x=1)
        else:P['teams'].append(dict(id=t['id'],en=t['en'],ar=t['ar'],p=t['p']))
    has={t['id']:{p[0] for p in t['p']} for t in P['teams']};P['squads']=E['up']
    for m in P['m']:
        if 'L' not in m:continue
        q=[has[m['h']],has[m['a']]];m['g']=[g for g in m.get('g',[]) if g[1] in q[g[0]]]
        m['L']=[{**l,'s':[k for k in l['s'] if k in q[i]],'u':[u for u in l['u'] if u[0] in q[i] and u[1] in q[i]],'b':[b for b in l['b'] if b[0] in q[i]]} for i,l in enumerate(m['L'])]
    now={x for m in P['m'] if m['d']>'2026-07' for x in(m['h'],m['a'])}   # who plays in this league this season, where the schedule is known
    for t in P['teams']:
        if now and t['id'] not in now and any(t['id'] in(m['h'],m['a']) for m in P['m']):   # a promoted club added above has no matches here yet, and stays in
            t['x']=1;print('  not in the league now:',t['en'])
    json.dump(P,open(f,'w'),ensure_ascii=False,separators=(',',':'));print(lg,len(P['teams']),'clubs,',sum(len(t['p']) for t in P['teams']),'players')
