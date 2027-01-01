# the app's icons, drawn from the mark in app.js. Run from "source".
import re
from playwright.sync_api import sync_playwright as P
m=re.search(r"MARK='(<svg.*?</svg>)'",open('app/app.js').read())[1]
with P() as p:
    b=p.chromium.launch()
    for n,s,k in(('192',192,.8),('512',512,.8),('mask',512,.62)):
        g=b.new_page(viewport={'width':s,'height':s});g.set_content(f'<body style="margin:0;background:#0b4a9e;display:grid;place-items:center;height:100vh">{m.replace("<svg ",f"<svg width={int(s*k)} height={int(s*k)} ")}</body>');g.screenshot(path=f'icons/plan-{n}.png')
    b.close()
# the Android icon's front layer: the mark on a white disc, inside the safe middle of a 108 dp square
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':432,'height':432});k=int(432*.56);g.set_content(f'<body style="margin:0;display:grid;place-items:center;height:100vh">{m.replace("<svg ",f"<svg width={k} height={k} ")}</body>');g.screenshot(path='../android/app/src/main/res/drawable-nodpi/ic_fore.png',omit_background=True);b.close()
