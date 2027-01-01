import subprocess as sp,re,time,xml.etree.ElementTree as T
sh=lambda *a:sp.run(['adb',*a],capture_output=True).stdout
def nodes():
    for _ in range(4):
        sh('shell','uiautomator','dump','/sdcard/u.xml');x=sh('exec-out','cat','/sdcard/u.xml').decode('utf8','ignore')
        try:return[(n.get('text') or n.get('content-desc') or '',[int(v) for v in re.findall(r'\d+',n.get('bounds'))]) for n in T.fromstring(x).iter('node')]
        except Exception:time.sleep(3)
    return[]
def calm():
    # the emulator's own launcher sometimes hangs and covers the screen
    for _ in range(4):
        c=[b for s,b in nodes() if s=='Close app']
        if not c:return
        sh('shell','input','tap',str((c[0][0]+c[0][2])//2),str((c[0][1]+c[0][3])//2));time.sleep(3)
calm()
def shot(n):open(f'shots/{n}.png','wb').write(sh('exec-out','screencap','-p'))
def tap(t,tries=6):
    calm()
    for i in range(tries):
        for s,b in nodes():
            if t in s and b[3]>b[1] and 150<(b[1]+b[3])//2<2200:sh('shell','input','tap',str((b[0]+b[2])//2),str((b[1]+b[3])//2));print('tapped',t,b,flush=True);time.sleep(4);return True
        sh('shell','input','swipe','500','1500','500','800','400');time.sleep(2)
    print('NOT FOUND',t,[s for s,_ in nodes() if s][:40],flush=True);return False
import sys
if 'calm' in sys.argv:sys.exit()
if 'ar' in sys.argv:
    shot('9-ar-home');tap('الدوري الأردني');tap('الرمثا');tap('الوحدات');time.sleep(3);shot('a-ar-plan');tap('نسخ لواتساب',10);shot('b-share');sh('shell','input','keyevent','4');time.sleep(2)
    print('launcher name',[s for s,_ in nodes() if s][:6]);sys.exit()
tap('Jordanian Pro League');shot('2-teams');tap('Al-Ramtha');shot('3-opponent');tap('Al-Wehdat');time.sleep(3);shot('4-plan')
sh('shell','input','keyevent','4');time.sleep(3);shot('5-back');print('after back',[s for s,_ in nodes() if s][:12])
tap('Privacy policy',12);shot('6-privacy');sh('shell','input','keyevent','4');time.sleep(5);shot('7-back-home');print('after privacy back',[s for s,_ in nodes() if s][:12])
