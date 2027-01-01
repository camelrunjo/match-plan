from playwright.sync_api import sync_playwright as P
import json,re,datetime
store={};pages=[];writes=[0]
STUB="""(()=>{let cb=null;const snap=o=>({metadata:{fromCache:false},docs:Object.entries(o).map(([id,d])=>({id,data:()=>d}))});
window.__push=o=>cb&&cb(snap(o));window.claude={use:async n=>n=='user'?{id:async()=>'U'}:n=='db'?{doc:p=>({set:d=>window.__set(p.split('/').pop(),JSON.stringify(d)),delete:()=>window.__set(p.split('/').pop(),'')}),collection:()=>({onSnapshot:f=>{cb=f;window.__get().then(s=>f(snap(JSON.parse(s))))}})}:null}})()"""
def setd(k,v):
    writes[0]+=1
    if v:store[k]=json.loads(v)
    else:store.pop(k,None)
    for g in pages:pend.add(g)
pend=set()
def flush(n=12):
    for _ in range(n):
        for g in list(pend):
            pend.discard(g);g.evaluate("o=>window.__push(o)",store)
        for g in pages:g.wait_for_timeout(40)
def cards(g):return [x.replace('\n',' ')[:170] for x in g.locator('.ad').all_inner_texts()]
with P() as p:
    b=p.chromium.launch()
    for i in range(2):
        c=b.new_context(viewport={'width':390,'height':844},locale='ar');c.expose_function('__set',setd);c.expose_function('__get',lambda:json.dumps(store));c.add_init_script(STUB);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8124/');pages.append(g)
    A,B=pages;A.click('[data-v=wc]');A.wait_for_selector('.tg');A.click('.tg button >> text=الأردن');A.click('.tg button >> text=الجزائر');A.wait_for_selector('.tk');flush()
    A.click('nav [data-v=live]');A.click('[data-act=lgo]');flush();B.click('nav [data-v=live]' if B.is_visible('nav') else '.go >> nth=0');B.wait_for_selector('#clk');print('phone 2 sees match',B.inner_text('.sb').split())
    for _ in range(30):A.click('[data-act=ladj][data-v="1"]')
    flush();B.click('[data-act=lpad]');B.screenshot(path='/tmp/c1.png',full_page=True)
    for _ in range(5):B.click('[data-act=lst][data-v=op-sot] >> visible=true')
    for _ in range(6):B.click('[data-act=lst][data-v=op-co] >> visible=true')
    A.click('[data-act=lga] >> visible=true');A.click('dialog [data-v=a]') # at the same moment, before any sync
    flush();w=writes[0];flush();print('settled',writes[0]==w,'| coach phone',cards(A)[:3]);print('assistant phone score',B.inner_text('.sb').split())
    B.click('[data-act=lstx][data-v=op-co] >> visible=true');flush();print('corner removed on both',A.locator('[data-act=lst][data-v=op-co] strong').first.inner_text(),B.locator('[data-act=lst][data-v=op-co] >> visible=true').inner_text().split()[0])
    B.click('[data-act=lpo][data-v=op] >> visible=true');flush();print('possession on',A.locator('[data-act=lpo][data-v=op]').last.get_attribute('aria-pressed'));A.evaluate('scrollTo(0,0)');A.screenshot(path='/tmp/c2.png',full_page=True)
    A.click('[data-act=lundo]');flush();print('undo goal on both',A.inner_text('.sb').split()[1:4],B.inner_text('.sb').split()[1:4]);A.click('[data-act=lper]');flush();A.click('[data-act=lper]');flush();print('B clock',B.inner_text('#clk'));A.click('[data-act=lend]');A.click('[data-act=lfin]');flush();print('ended on both',B.locator('#clk').count(),'writes',writes[0],'overflow',B.evaluate('document.documentElement.scrollWidth'))
    # free standalone file with the open German source (simulated answers)
    now=datetime.datetime.now(datetime.timezone.utc);iso=lambda h:(now+datetime.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')
    T=['FC Bayern München','SV Werder Bremen','Bayer 04 Leverkusen','Eintracht Frankfurt','FC Augsburg','1. FSV Mainz 05','1. FC Köln','SV 07 Elversberg','Hamburger SV','RB Leipzig','Borussia Dortmund','SC Freiburg','VfB Stuttgart','1. FC Union Berlin','TSG Hoffenheim','FC Schalke 04','Borussia Mönchengladbach','SC Paderborn 07']
    st={'n':1}
    def mk(i,h,a,t,fin,g=()):return dict(matchID=i,matchDateTimeUTC=iso(t),team1=dict(teamName=h),team2=dict(teamName=a),matchIsFinished=fin,matchResults=[dict(resultTypeID=2,pointsTeam1=2,pointsTeam2=1)] if fin else [],goals=list(g))
    G=lambda a,b,n,m:dict(scoreTeam1=a,scoreTeam2=b,goalGetterName=n,matchMinute=m)
    live=lambda:mk(999,T[0],T[10],-.5,st['n']>3,[G(0,1,'S. Guirassy',12),G(1,1,'H. Kane',25)][:st['n']])
    season=[mk(k,T[k%18],T[(k*5+1)%18 if (k*5+1)%18!=k%18 else (k+3)%18],-24*7*(1+k//9%14),True) for k in range(250)]
    def route(r):
        u=r.request.url;d=live() if u.endswith('/999') else season+[live()];r.fulfill(json=d,headers={'access-control-allow-origin':'*'})
    c=b.new_context(viewport={'width':390,'height':844},locale='ar');c.route('https://api.openligadb.de/**',route);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8125/');g.click('[data-v=de]');g.wait_for_selector('.tg');g.click('.tg button >> text=بايرن');g.click('.tg button >> text=دورتموند');g.wait_for_selector('.tk');print('free: opened',g.inner_text('#top b'))
    g.click('nav [data-v=live]');g.click('[data-act=lfind]');g.wait_for_selector('[data-act=llink]');g.click('[data-act=llink]');g.wait_for_timeout(500);print('LIVE',g.inner_text('.sb').split(),g.inner_text('#clk'),g.inner_text('.lk'));st['n']=2;g.click('[data-act=lsync]');g.wait_for_timeout(300);print(g.inner_text('.sb').split(),[x for x in g.locator('#v p').all_inner_texts() if 'تلقائي' in x][:3]);st['n']=9;g.click('[data-act=lsync]');g.wait_for_timeout(300);print(g.inner_text('#clk'),g.inner_text('#toast'))
    c=b.new_context(viewport={'width':390,'height':844},locale='en-GB');c.route('https://api.openligadb.de/**',lambda r:r.abort());g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8125/');g.click('[data-v=de]');g.wait_for_selector('.tg');g.click('.tg button >> nth=0');g.click('.tg button >> nth=0');g.wait_for_selector('.tk');g.click('nav [data-v=live]');g.click('[data-act=lfind]');g.wait_for_timeout(500);print('source down:',g.inner_text('.err'));g.click('[data-act=lgo]');g.click('[data-act=lpad]');print('arabic',re.findall('[\u0600-\u06ff]+',g.inner_text('body').replace('العربية','')));b.close()
