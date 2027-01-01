import json,os
h=open('app/index.html').read()
L="s.src=f+(l=='en'&&!/live|feed|free|bsd|crests/.test(f)?'.en':'')+'.js';s.async=false;";assert L in h
h=h.replace(L,"s.textContent=document.getElementById('src-'+f+(l=='en'&&!/live|feed|free|bsd|crests/.test(f)?'.en':'')).textContent;")
P=''.join(f'<script type="text/plain" id="src-{n}{x}">\n'+open(f'app/{n}{x}.js').read()+'\n</script>\n' for n,x in[(n,x) for x in['','.en'] for n in['engine','jordan','app']]+[('live',''),('feed',''),('free',''),('bsd',''),('crests','')])
K=''.join(f'<script type="application/json" id="pack-{k}">'+open(f'app/packs/{k}.json').read().replace('<','\\u003c')+'</script>\n' for k in['wc','jo','sa','ua','qa','kw','en','es','it','de','l1','at','tr'])
os.makedirs('out/free',exist_ok=True);open('out/free/index.html','w').write(h.replace("<script>{let l=null","<script>window.FREE=true</script>\n"+K+P+"<script>{let l=null"))
h=h.replace("<script>{let l=null","<script>window.HOSTED=true</script>\n"+P+"<script>{let l=null");assert 'HOSTED=true' in h
os.makedirs('out',exist_ok=True)
open('out/worker.js','w').write('''// تطبيق «خطة المباراة» مع جسر آمن إلى API-Football. يُلصق كاملًا في Cloudflare Workers.
// يحتاج سرّين في الإعدادات (Variables and Secrets): API_KEY مفتاح المزود، و APP_CODE رمز الدخول الذي تختاره.
const ALLOW = { countries: [], leagues: ['country'], teams: ['league', 'season'], fixtures: ['league', 'season', 'team', 'ids'], 'players/squads': ['team'] };
const json = (o, s) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json' } });
// الهاتف يسأل الخادم كل مرة، والخادم وحده يحفظ الرد مؤقتًا
const out = r => new Response(r.body, { status: r.status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
export default {
  async fetch(req, env, ctx) {
    const u = new URL(req.url);
    if (req.method !== 'GET') return json({ error: 'method' }, 405);
    if (!u.pathname.startsWith('/api/')) return new Response(PAGE, { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-cache', 'x-robots-tag': 'noindex', 'x-content-type-options': 'nosniff', 'x-frame-options': 'DENY' } });
    if (!env.API_KEY || !env.APP_CODE) return json({ error: 'setup' }, 500);
    let code = ''; try { code = decodeURIComponent(req.headers.get('x-code') || ''); } catch {}
    if (code !== env.APP_CODE) return json({ error: 'code' }, 401);
    const path = u.pathname.slice(5), ok = Object.hasOwn(ALLOW, path) && ALLOW[path];
    if (!ok) return json({ error: 'path' }, 404);
    const q = new URLSearchParams();
    for (const k of ok) { const v = u.searchParams.get(k); if (v && /^[\\w-]{1,300}$/.test(v)) q.set(k, v); }
    if (ok.length && ![...q].length) return json({ error: 'query' }, 400);
    // نحفظ الرد الناجح ساعة لتوفير الطلبات
    const cache = typeof caches !== 'undefined' ? caches.default : null, key = new Request(u.origin + '/cache/' + path + '?' + q);
    const hit = cache && await cache.match(key); if (hit) return out(hit);
    let r; try { r = await fetch('https://v3.football.api-sports.io/' + path + '?' + q, { headers: { 'x-apisports-key': env.API_KEY } }); } catch { return json({ error: 'upstream' }, 502); }
    const t = await r.text(), good = r.ok && /"errors"\\s*:\\s*\\[\\s*\\]/.test(t);
    // مباراة واحدة: 15 ثانية وهي جارية، وساعة بعد انتهائها. جدول الفريق: 10 دقائق
    const one = path === 'fixtures' && q.get('ids') && !q.get('ids').includes('-');
    const ttl = one ? (/"short"\\s*:\\s*"(FT|AET|PEN)"/.test(t) ? 3600 : 15) : path === 'fixtures' && q.get('team') ? 600 : 3600;
    const res = new Response(t, { status: r.ok ? 200 : 502, headers: { 'content-type': 'application/json', 'cache-control': good ? 'public, max-age=' + ttl : 'no-store' } });
    if (good && cache) ctx.waitUntil(cache.put(key, res.clone()));
    return out(res);
  }
};
const PAGE = '''+json.dumps(h,ensure_ascii=False)+';\n')
