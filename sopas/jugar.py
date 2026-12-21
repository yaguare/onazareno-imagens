from playwright.sync_api import sync_playwright as P
import subprocess,re,json,html,sys
import sys,os,importlib
T=sys.argv[1];AQUI=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.getcwd(),AQUI+'/bancos'];S=importlib.import_module('s'+T).S
b0=int(sys.argv[2]);h=subprocess.run(['curl','-sSL','https://jugamos.us/sopa-de-letras/de-animales/sopa-de-letras-de-animales/'],capture_output=True,text=True).stdout
css=re.search(r'<style id="jg-sopa-inline-css">(.*?)</style>',h,re.S)[1];js=re.search(r'<script id="jg-sopa-js-after">(.*?)</script>',h,re.S)[1]
malos=0
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for i,k in enumerate(S):
        c=open(f'sopa{T}-{k}.html').read()
        for n in('facil','medio','dificil'):
            s=json.loads(subprocess.run(['php',AQUI+'/gen.php',f'sopa{T}-{k}.html',str(b0+i),n],capture_output=True,text=True).stdout)
            div=f'<div class="jgs"><div class="jl-sopa" data-grilla="{html.escape("|".join(s["grilla"]))}" data-palabras="{html.escape("|".join(s["palabras"]))}"></div></div>'
            d=re.sub(r'<script type="application/json".*?</script>',lambda m:div,c,flags=re.S)
            open('/tmp/l.html','w').write('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><style>body{font:18px/1.6 sans-serif;margin:0;padding:22px;background:#fbf6f0}*{box-sizing:border-box}img{max-width:100%;height:auto}'+css+'</style><body>'+d+'<script>'+js+'</script>')
            g=b.new_page(viewport={'width':390,'height':900});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto('file:///tmp/l.html')
            G=s['grilla'];N=len(G);nu=0
            for w in s['palabras']:
                t=re.sub('[^A-ZÑ0-9]','',w.upper().translate(str.maketrans('ÁÉÍÓÚÜ','AEIOUU')));L=len(t)-1
                hit=[(r,c,r+a*L,c+e*L) for r in range(N) for c in range(N) for a in(-1,0,1) for e in(-1,0,1) if(a or e) and 0<=r+a*L<N and 0<=c+e*L<N and all(G[r+a*q][c+e*q]==t[q] for q in range(L+1))]
                nu+=len(hit)!=1
                for rr,cc in(hit[0][:2],hit[0][2:]): g.locator(f".jl-celda[data-f=\"{rr}\"][data-c=\"{cc}\"]").click()
            fin=g.locator('.jl-felicitacion').is_visible();an=g.evaluate('document.documentElement.scrollWidth')
            ok=fin and not nu and not s['fallos'] and s['lado']==s['pedido'] and an<=390 and not er;malos+=not ok
            print(b0+i,k,n,len(s['palabras']),'OK' if ok else ('MAL',nu,s['fallos'],s['lado'],an,er))
            g.close()
print('con problema:',malos)
