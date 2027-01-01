from playwright.sync_api import sync_playwright as P
import re
def adv(g):return [x.replace('\n',' | ') for x in g.locator('.ad').all_inner_texts()]
with P() as p:
    b=p.chromium.launch()
    for loc in('ar','en-GB'):
        L=loc[:2];c=b.new_context(viewport={'width':390,'height':844},locale=loc);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.clock.install()
        g.goto('http://localhost:8124/');g.wait_for_selector('.hero');g.click('[data-v=en]');g.clock.run_for(500);g.wait_for_selector('.tg');g.click('.tg button >> text=/ليفربول|Liverpool/');g.click('.go.pri');g.clock.run_for(800);g.wait_for_selector('.tk')
        g.click('nav [data-v=live]');g.screenshot(path=f'/tmp/l0{L}.png');g.click('[data-act=lgo]');print('0',adv(g))
        def to(n):g.clock.fast_forward(n*60000);g.clock.run_for(1500)
        to(20);print(g.inner_text('#clk'));g.click('[data-act=lga]');g.click('dialog [data-v=r]');g.click('[data-act=lnote][data-v=r]');print("20 conceded",adv(g));g.click('[data-act=lnote][data-v=c]')
        to(15);print('35',g.inner_text('#clk'),adv(g));to(12);print(g.inner_text('#clk'));g.click('[data-act=lper]');print('HT',adv(g));g.evaluate('scrollTo(0,0)');g.screenshot(path=f'/tmp/l1{L}.png',full_page=True)
        
        if g.locator('[data-act=ldo]').count():g.click('[data-act=ldo] >> nth=0');print('applied',g.inner_text('#v h2 >> nth=3'))
        g.click('[data-act=lper]')
        to(17);g.click('.tk >> nth=2');g.click('[data-act=lyc]');g.click('.tk >> nth=5');g.click('[data-act=ltir]');print(g.inner_text('#clk'),adv(g));g.evaluate('scrollTo(0,0)');g.screenshot(path=f'/tmp/l3{L}.png',full_page=True)
        if g.locator('.l2 [data-act=ldo]').count():g.click('.l2 [data-act=ldo]');print('APPLIED',g.inner_text('#v h2 >> nth=3'),'| then:',adv(g)[:2])
        g.click('[data-act=lgf]');g.click('dialog .it >> nth=9');g.click('dialog .it >> nth=3');to(16);print('level late',g.inner_text('#clk'),adv(g))
        g.click('.tk >> nth=2');g.click('[data-act=lrc]');print('RED',adv(g));g.click('[data-act=ldo] >> nth=0');g.evaluate('scrollTo(0,0)');g.clock.run_for(4000);g.screenshot(path=f'/tmp/l2{L}.png',full_page=True);print('tokens',g.locator('.tk').count(),adv(g))
        g.click('[data-act=lundo]');g.click('.tk >> nth=0');g.click('[data-act=linj]');print('GK injured',adv(g)[:2]);g.click('[data-act=lundo]')
        g.click('.tk >> nth=0');g.click('[data-act=lrc]');print('GK red + red',adv(g)[:2]);g.click('[data-act=lundo]')
        g.reload();g.clock.run_for(500);g.wait_for_selector('.hero');print('home:',g.inner_text('.go >> nth=0').replace('\n',' '));g.click('.go >> nth=0');to(20);print(g.inner_text('#clk'))
        if L=='en':print('arabic',re.findall('[\u0600-\u06ff]+',g.inner_text('body').replace('العربية','')))
        print('overflow',g.evaluate('document.documentElement.scrollWidth'));g.click('[data-act=lend]');g.click('[data-act=lfin]');print(g.inner_text('dialog')[:160].replace('\n',' '))
        d=g.evaluate("JSON.parse(localStorage['khutta:local']).D");m=[x for x in d.values() if x.get('src')=='live'][0];print(m['gf'],m['ga'],m['f'],{d[k]['name']:(v['min'],v['g'],v['a'],v['yc'],v['rc']) for k,v in m['ls'].items()},sum(v['min'] for v in m['ls'].values()),'live' in d)
        g.click('[data-act=x]');g.click('nav [data-v=live]');g.click('[data-act=lgo]');print('ms per tap',g.evaluate("(()=>{const t=performance.now();document.querySelector('[data-act=lorc]').click();return performance.now()-t})()"))
    b.close()
