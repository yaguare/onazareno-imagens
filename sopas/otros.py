import sys,re,html,subprocess,json,glob
def bl(s):
    s=re.sub(r'<(script|style).*?</\1>|<!--.*?-->|\[/?enl[^\]]*\]','',s,flags=re.S);return [re.findall(r'\w+',html.unescape(re.sub('<[^>]+>','',b)).lower()) for b in re.findall(r'<(?:p|li|h2|h3)[^>]*>(.*?)</(?:p|li|h2|h3)>',s,re.S)]
g=lambda s:{' '.join(b[i:i+8]) for b in bl(s) for i in range(len(b)-7)}
c=lambda u:subprocess.run(['curl','-sSL',u],capture_output=True,text=True).stdout
o={};n=0
for dom in('pizzajuegos.com','juegaletras.com'):
    for t in sys.argv[2:]:
        try: P=json.loads(c(f'https://{dom}/wp-json/wp/v2/posts?search={t}&per_page=10&_fields=link,content'))
        except Exception as e: print(dom,t,'sin respuesta');continue
        for p in P:
            if isinstance(p,dict):
                n+=1
                for x in g(p['content']['rendered']): o[x]=p['link']
print(n,'posts leídos',len(o))
N={f:g(open(f).read()) for f in glob.glob(f'sopa{sys.argv[1]}-*.html')}
for f in N:
    for x in N[f]:
        if x in o: print(f,x,o[x])
        for h in N:
            if h>f and x in N[h]: print(f,h,x)
