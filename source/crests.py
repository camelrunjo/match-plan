# Team pictures: crests/<league>/<English team name>.png|svg|webp|jpg -> app/crests.js, which the app uses in place of its own drawn badge.
# wc: national flags (flag-icons, MIT). Clubs: only official files that the club itself sent, with its written permission kept by the owner. None are taken from the web.
import json,os,base64,mimetypes
from playwright.sync_api import sync_playwright as P
out={};n=0
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':200,'height':200})
    for lg in sorted(os.listdir('crests')):
        if not os.path.isdir('crests/'+lg):continue
        T={t['en']:t for t in json.load(open(f'app/packs/{lg}.json'))['teams']};o=out.setdefault(lg,{})
        for f in sorted(os.listdir('crests/'+lg)):
            en,x=os.path.splitext(f)
            if x.lower() not in('.png','.svg','.webp','.jpg','.jpeg'):continue
            assert en in T,(lg,en,'no such team');flag=lg=='wc';w,h=(128,96) if flag else (128,128)
            g.set_viewport_size({'width':w,'height':h});u='data:'+(mimetypes.guess_type(f)[0] or 'image/png')+';base64,'+base64.b64encode(open(f'crests/{lg}/{f}','rb').read()).decode()
            g.set_content(f'<style>*{{margin:0}}img{{width:{w}px;height:{h}px;object-fit:{"cover" if flag else "contain"};display:block}}</style><canvas width={w} height={h} hidden></canvas><img src="{u}">');g.wait_for_function("document.images[0].complete&&document.images[0].naturalWidth")
            d=g.evaluate(f"(()=>{{const i=document.images[0],c=document.querySelector('canvas'),x=c.getContext('2d'),r=i.naturalWidth/i.naturalHeight,W={w},H={h};let w=W,h=H;if(!{int(flag)}){{if(r>1)h=W/r;else w=H*r}}x.drawImage(i,(W-w)/2,(H-h)/2,w,h);return c.toDataURL('image/webp',.86)}})()")
            o[en]=o[T[en]['ar']]=len(d);out.setdefault('_',[]).append((lg,en,T[en]['ar'],d));n+=1
    b.close()
L=out.pop('_',[]);R={}
for lg,en,ar,d in L:R.setdefault(lg,[]).append([en,ar,d])
open('app/crests.js','w').write('// made by crests.py\nconst CRESTS={};for(const[l,a]of Object.entries('+json.dumps(R,ensure_ascii=False,separators=(',',':'))+')){CRESTS[l]={};for(const[e,r,d]of a)CRESTS[l][e]=CRESTS[l][r]=d}\n')
print('team pictures',n,{k:len(v) for k,v in R.items()},os.path.getsize('app/crests.js')//1024,'KB')
