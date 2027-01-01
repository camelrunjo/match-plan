# the opponent's formation changes our plan, and the coach's choice is kept
from playwright.sync_api import sync_playwright as P
import http.server,threading,functools
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='app'));threading.Thread(target=srv.serve_forever,daemon=True).start()
with P() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5,locale='ar',timezone_id='Asia/Amman');g=c.new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:print('ERR',e))
    g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());g.goto(f'http://127.0.0.1:{srv.server_port}/')
    def pick(v,a,o):
        g.evaluate("v=>document.querySelector('[data-act=hcomp][data-v='+v+']').closest('details')?.setAttribute('open','')",v);g.click(f'[data-act=hcomp][data-v={v}] >> nth=0');g.wait_for_selector('.tg');g.click(f'.tg button:has-text("{a}") >> nth=0');g.wait_for_timeout(80);g.click(f'.tg button:has-text("{o}") >> nth=0');g.wait_for_timeout(300)
        if g.locator('[data-act=hgo]').count():g.click('[data-act=hgo]')
        g.wait_for_selector('.pitch .tk')
    bars=lambda:' '.join(g.locator('.bar').all_inner_texts()).replace('\n',' ')
    pick('fksa','الهلال','النصر');print('auto',bars())
    for f in('3-5-2','4-4-2','5-4-1'):
        g.click('.card [data-act=oppo]');g.select_option('#f-f',f);g.click('[data-act=ok]');g.wait_for_timeout(250);print('they play',f,'->',bars(),'|',g.locator('.pitch.sm .tk').count(),'|',' / '.join(g.locator('h3:has-text("لماذا") + ul li').all_inner_texts())[:260])
    for a,o in(('الخليج','الهلال'),('الهلال','الخليج')):
        g.click('[data-act=hhome]');pick('fksa',a,o);print(a,'v',o,bars(),'|',' / '.join(g.locator('h3:has-text("لماذا") + ul li').all_inner_texts())[:300],'|',g.inner_text('.stt').replace('\n',' '))
        print('   edge',[x.replace('\n',' ') for x in g.locator('.card:has(h2:text("أين نتفوق")) .du').all_inner_texts()],'hard',[x.replace('\n',' ') for x in g.locator('.card:has(h2:text("أخطر المواجهات")) .du').all_inner_texts()])
    g.screenshot(path='/tmp/shots/du.png',full_page=True)
    g.click('[data-act=hhome]');pick('wc','الأردن','الجزائر');print('wc',bars(),g.locator('.pitch.sm .tk').count());g.click('[data-act=hhome]');pick('fjor','الوحدات','الفيصلي');print('jor',bars(),g.locator('.pitch.sm').count(),g.inner_text('.card:has(h2:text("خطة الخصم"))').replace('\n',' '))
    print(g.evaluate('document.documentElement.scrollWidth'));b.close()
