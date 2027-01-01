from playwright.sync_api import sync_playwright as P
import http.server,threading,functools,re
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='app'));threading.Thread(target=srv.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{srv.server_port}/'
with P() as p:
    b=p.chromium.launch()
    for loc in('ar','en-GB'):
        L=loc[:2];c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5,locale=loc,timezone_id='Asia/Amman');g=c.new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:print('ERR',e));g.on('dialog',lambda d:d.accept())
        g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        g.goto(U);g.wait_for_selector('.hero');g.screenshot(path=f'/tmp/shots/f{L}0.png',full_page=True)
        def go(v,team,opp):
            g.evaluate("v=>document.querySelector('[data-act=hcomp][data-v='+v+']').closest('details')?.setAttribute('open','')",v);g.click(f'[data-act=hcomp][data-v={v}]');g.wait_for_selector('.tg');n=g.locator('.tg button').count()
            g.click(f'.tg button:has-text("{team}") >> nth=0');g.wait_for_timeout(80);a=g.locator('.go.pri').count()
            if opp:g.click(f'.tg button:has-text("{opp}") >> nth=0')
            else:g.click('.go.pri')
            g.wait_for_timeout(250)
            if g.locator('[data-act=hgo]').count():g.click('[data-act=hgo]')
            g.wait_for_selector('.pitch .tk');print(L,v,n,'auto',a,g.inner_text('.vs').replace('\n',' '),'|',g.inner_text('.kp').replace('\n',' '),'|',' '.join(g.locator('.tk span').all_inner_texts())[:120])
            r=g.evaluate("(()=>{const D=Object.keys(localStorage).filter(k=>k!='khutta:lang').map(k=>{try{return JSON.parse(localStorage[k]).D}catch{}}).find(x=>x?.cfg);return {cfg:D.cfg,m:Object.values(D).filter(x=>x.t=='m').length,o:Object.values(D).find(x=>x.t=='o'&&D.cfg.next.o==x.id)}})()");print('   matches',r['m'],'opp',len(r['o']['ms']),r['o']['f'],r['o']['keys'][:150],'| fp',r['cfg'].get('fp'),g.evaluate('document.documentElement.scrollWidth'))
        ar=L=='ar'
        go('fksa','الهلال' if ar else 'Al-Hilal','');g.screenshot(path=f'/tmp/shots/f{L}1.png',full_page=True)
        g.click('.lk [data-act=pos]');g.wait_for_timeout(100);g.click('[data-act=ok]');g.wait_for_timeout(200);print('   note left',g.locator('.lk').count())
        g.click('nav [data-v=games]');g.screenshot(path=f'/tmp/shots/f{L}2.png');g.click('[data-act=hhome]')
        for v,t,o in(('fjor','الوحدات','الفيصلي') if ar else('fjor','Wehdat','Faisaly')),(('fnat','السعودية','الكويت') if ar else('fnat','Saudi','Kuwait')),(('fegy','الزمالك','') if ar else('fegy','Zamalek','')),(('fqat','السد','') if ar else ('fqat','Sadd','')),(('ftun','الترجي','') if ar else ('ftun','Esp','')):go(v,t,o);g.click('[data-act=hhome]')
        if not ar:print('arabic',re.findall('[\u0600-\u06ff]+',g.inner_text('body').replace('العربية',''))[:4])
        g.click('[data-v=wc]');g.wait_for_selector('.tg');print('wc ok')
    b.close()
