from playwright.sync_api import sync_playwright as P
import re
with P() as p:
    b=p.chromium.launch()
    for loc in('ar','en-GB'):
        L=loc[:2];c=b.new_context(viewport={'width':390,'height':844},locale=loc);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e))
        g.goto('http://localhost:8124/');g.wait_for_selector('.hero');g.screenshot(path=f'/tmp/h1{L}.png',full_page=True);print(L,'nav hidden',not g.is_visible('nav'),g.evaluate('document.documentElement.scrollWidth'))
        def ar(n):
            if L=='en':print(n,re.findall('[\u0600-\u06ff]+',g.inner_text('body').replace('العربية',''))[:3])
        ar('home');g.click('[data-v=wc]');g.wait_for_selector('.tg');ar('team');g.screenshot(path=f'/tmp/h2{L}.png');g.fill('#hq','الأر' if L=='ar' else 'jord');print('search',g.locator('.tg button:visible').count());g.click('.tg button:visible >> nth=0');g.wait_for_timeout(80);g.screenshot(path=f'/tmp/h3{L}.png');g.click('.tg button >> nth=5');g.wait_for_selector('.tk')
        print(g.inner_text('#top').replace('\n',' ')[:90]);g.wait_for_timeout(100);g.screenshot(path=f'/tmp/h4{L}.png');ar('plan')
        g.click('[data-act=hhome]');print(g.inner_text('.go >> nth=0').replace('\n',' '));g.click('[data-v=en]');g.wait_for_selector('.tg');g.click('.tg button >> nth=0');g.click('.go.pri');g.wait_for_selector('.tk');print('no-edit switch ok',g.inner_text('#top b'))
        g.click('nav [data-v=team]');g.click('.it >> nth=2');g.click('[data-act=ok]');g.click('[data-act=hhome]');g.click('[data-v=at]');g.wait_for_selector('.tg');g.click('.tg button >> nth=0');g.click('.tg button >> nth=0');g.wait_for_timeout(80);print('sure:',g.inner_text('#v').replace('\n',' '));ar('sure');g.click('[data-act=hgo]');g.wait_for_selector('.tk');print(g.inner_text('#top b'))
        g.reload();g.wait_for_selector('.hero');print('reload home:',g.inner_text('.go >> nth=0').replace('\n',' '))
        g.click('[data-act=hnew]');g.fill('[data-k=club]','X FC');g.click('[data-act=ok]');print('own:',g.inner_text('#top b'),g.locator('.it').count())
        g.click('[data-act=hhome]');g.click('#top [data-act=lang]');g.wait_for_timeout(500);print(g.evaluate('document.documentElement.dir'),g.inner_text('.hero h1'))
    b.close()
