# Puts the finished app (../index.html) into the Android project: same page, with its fonts inside so that it works without internet.
import re,os
R=os.path.dirname(os.path.abspath(__file__));W=R+'/app/src/main/assets/www/'
s=open(R+'/../index.html').read()
def r(p,b):
    global s
    s,n=re.subn(p,lambda _:b,s);assert n==1,(p,n)
r(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>','<link rel="stylesheet" href="fonts/fonts.css">')
r(r'<meta name="claude:search"[^>]*>\n','')
open(W+'index.html','w').write(s);open(W+'privacy.html','w').write(open(R+'/../privacy.html').read());print('www ready',len(s)//1024,'KB')
