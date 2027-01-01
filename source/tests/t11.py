from playwright.sync_api import sync_playwright as P
import datetime,re,json
now=datetime.datetime.now(datetime.timezone.utc);iso=lambda h:(now+datetime.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')
TM={1:'Al-Hilal SFC',2:'Al-Nassr',3:'Al-Ittihad Club',4:'NEOM SC'};st={'n':0};calls=[0]
def pl(t):return [{'player_id':t*100+i,'name':f'P{t}-{i}','jersey_number':i+1,'position':'G' if i in(0,11) else 'DDDDMMMFFF'[i-1] if i<11 else 'DDMMFFF'[(i-12)%7],'captain':i==5} for i in range(18)]
EV=[];k=500
for i in range(12):
    a,b=[(1,2),(3,4),(1,3),(2,4),(4,1),(2,3)][i%6];EV.append(dict(id=k,league_id=77,season_id=9,home_team=TM[a],away_team=TM[b],home_team_id=a,away_team_id=b,event_date=iso(-24*7*(i+1)),status='finished',home_score=2,away_score=1));k+=1
LIVE=lambda:dict(id=999,league_id=77,season_id=9,home_team=TM[1],away_team=TM[2],home_team_id=1,away_team_id=2,event_date=iso(-.6),status='finished' if st['n']>=3 else 'live',current_minute=[12,36,64,90][min(st['n'],3)],home_score=0,away_score=0 if st['n']<1 else 1)
def inc(e):
    if e['id']!=999:h,a=e['home_team_id'],e['away_team_id'];return [dict(type='goal',minute=20,is_home=True,player='P%d-9'%h,player_id=h*100+9,assist='P%d-7'%h),dict(type='goal',minute=50,is_home=True,player='P%d-10'%h,player_id=h*100+10),dict(type='goal',minute=70,is_home=False,player='P%d-9'%a,player_id=a*100+9),dict(type='substitution',minute=60,is_home=True,player_in='P%d-15'%h,player_out='P%d-8'%h,player_in_id=h*100+15,player_out_id=h*100+8),dict(type='period',text='HT')]
    m=e['current_minute'];return [x for x in[dict(type='card',minute=10,is_home=True,player='P1-5',player_id=105,card_type='yellow'),dict(type='goal',minute=30,is_home=False,player='P2-9',player_id=209),dict(type='substitution',minute=58,is_home=True,player_in='P1-16',player_out='P1-6'),dict(type='card',minute=63,is_home=True,player='P1-3',player_id=103,card_type='red'),dict(type='goal',minute=64,is_home=False,player='P2-9',rescinded=True)] if x['minute']<=m]
def route(r):
    calls[0]+=1;u=r.request.url;p=u.split('/api/v2/')[1].split('?')[0];H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if r.request.method=='OPTIONS':return r.fulfill(status=204,headers=H)
    if r.request.headers.get('authorization')!='Token good':return r.fulfill(status=401,json={},headers=H)
    lst=lambda x:dict(count=len(x),next=None,previous=None,results=x);s=p.strip('/').split('/')
    if p=='leagues/':j=lst([dict(id=1,name='Premier League',country='England'),dict(id=77,name='Saudi Pro League',country='Saudi Arabia'),dict(id=5,name='Botola Pro',country='Morocco'),dict(id=6,name="Women's Africa Cup of Nations",country='Africa'),dict(id=8,name='Africa Cup of Nations',country='Africa')])
    elif s[-1]=='seasons':j=lst([dict(id=8,name='2025/26',start_date='2025-08-20',end_date='2026-05-20'),dict(id=9,name='2026/27',start_date='2026-08-20',end_date='2027-05-20')])
    elif p=='events/':j=lst([LIVE()]) if 'team_id' in u else lst(EV+[LIVE()]) if 'season_id=9' in u else lst([])
    else:
        e=LIVE() if s[1]=='999' else next(x for x in EV if x['id']==int(s[1]));sub=s[2] if len(s)>2 else ''
        if sub=='commentary':
            K={'goal':'goal','substitution':'substitution'};ho=e['home_team_id'];aw=e['away_team_id'];z=[]
            for x in inc(e):
                if x['type'] not in('goal','card','substitution') or x.get('rescinded'):continue
                nm=lambda n:dict(id=int(n[1:].split('-')[0])*100+int(n.split('-')[1]),name=n) if n else None
                ty=x['type'] if x['type']!='card' else x['card_type']+'_card';a,b2=(x['player_out'],x['player_in']) if ty=='substitution' else (x['player'],x.get('assist'))
                z.append(dict(id=str(len(z)),period=1 if x['minute']<=45 else 2,minute=x['minute'],added_time=None,type=ty,team='home' if x['is_home'] else 'away',player=nm(a),related_player=nm(b2)))
            return r.fulfill(json=dict(event_id=e['id'],commentary=z),headers=H)
        if sub=='player-stats':return r.fulfill(json=dict(event_id=e['id'],player_stats=[dict(player_id=t*100+i,minutes_played=90 if i<11 else 0,rating=6.5+i/10 if i<11 else None) for t in(e['home_team_id'],e['away_team_id']) for i in range(18)]),headers=H)
        side=lambda t:dict(formation='4-4-2',players=pl(t)[:11],substitutes=pl(t)[11:],confidence=None)
        j=e if not sub else dict(event_id=e['id'],lineup_status='confirmed',lineups=dict(home=side(e['home_team_id']),away=side(e['away_team_id']))) if sub=='lineups' else inc(e) if sub=='incidents' else dict(event_id=e['id'],stats=dict(home=dict(ball_possession=33,total_shots=2,shots_on_target=0,corner_kicks=1,xg=dict(actual=.1)),away=dict(ball_possession=67,total_shots=12,shots_on_target=6,corner_kicks=7),first_half={}),shotmap=[],momentum=[dict(m=1,v=3)])
    r.fulfill(json=j,headers=H)
adv=lambda g:[x.replace('\n',' ')[:130] for x in g.locator('.ad').all_inner_texts()]
with P() as p:
    b=p.chromium.launch()
    for loc in('ar','en-GB'):
        st['n']=0;calls[0]=0;c=b.new_context(viewport={'width':390,'height':844},locale=loc);c.route('https://sports.bzzoiro.com/**',route);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8125/');g.wait_for_selector('.hero');g.screenshot(path='/tmp/b0.png',full_page=True)
        g.click('[data-act=bopen]');g.fill('#bk','bad');g.click('[data-act=bsave]');g.wait_for_timeout(300);print('bad key:',g.inner_text('#toast'));g.screenshot(path='/tmp/b1.png');g.fill('#bk','Token good');g.click('[data-act=bsave]');g.wait_for_selector('[data-act=bl]');print([x.replace('\n',' ') for x in g.locator('[data-act=bl]').all_inner_texts()]);g.screenshot(path='/tmp/b2.png')
        g.click('[data-act=brep]');g.wait_for_selector('dialog textarea');rep=json.loads(g.input_value('dialog textarea'));print('report',rep['read'],'key leaked','good' in json.dumps(rep));g.click('[data-act=x]')
        g.click('[data-act=bl] >> nth=0');g.wait_for_selector('.tg');print(g.locator('.tg button').all_inner_texts());g.click('.tg button >> text=/الهلال|Hilal/');g.click('.tg button >> text=/النصر|Nassr/');g.wait_for_selector('dialog[open]',timeout=8000);print(g.inner_text('#dt'),'calls',calls[0]);g.click('[data-act=ok]')
        d=g.evaluate("JSON.parse(localStorage['khutta:local']).D");m=[x for x in d.values() if x['t']=='m'];print('rated',sum(1 for x in m for l in x['ls'].values() if l['rt']),len(m),'matches',m[0]['f'],m[0]['ls'].get('ap109'),len([1 for x in d.values() if x['t']=='p']),'players; key in data:','good' in json.dumps(d))
        g.click('nav [data-v=live]');g.click('[data-act=lfind]');g.wait_for_selector('[data-act=llink]');g.click('[data-act=llink]');g.wait_for_timeout(600)
        for i in range(4):
            print('LIVE',' '.join(g.inner_text('.sb').split()),g.inner_text('#clk'),adv(g)[:3])
            if i==1:g.evaluate('scrollTo(0,0)');g.screenshot(path='/tmp/b3.png',full_page=True)
            st['n']+=1;g.click('[data-act=lsync]');g.wait_for_timeout(400)
        print('arabic' if loc!='ar' else '',re.findall('[\u0600-\u06ff]+',g.inner_text('body').replace('العربية',''))[:5] if loc!='ar' else '','overflow',g.evaluate('document.documentElement.scrollWidth'))
    b.close()
