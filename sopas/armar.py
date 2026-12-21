import json,re,html,hashlib,unicodedata,os,glob
import sys,os,importlib
T=sys.argv[1];AQUI=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.getcwd(),AQUI+'/bancos'];S=importlib.import_module('s'+T).S
B=lambda t,x,a='':f'<!-- wp:{t}{a} -->\n{x}\n<!-- /wp:{t} -->'
P=lambda x,n=0:B('paragraph',f'<p class="ei-nao">{x}</p>',' {"className":"ei-nao"}') if n else B('paragraph',f'<p>{x}</p>')
H=lambda x:B('heading',f'<h2 class="wp-block-heading">{x}</h2>')
H3=lambda x:B('heading',f'<h3 class="wp-block-heading">{x}</h3>',' {"level":3}')
UL=lambda L:B('list','<ul class="wp-block-list">'+''.join(f'<!-- wp:list-item -->\n<li>{x}</li>\n<!-- /wp:list-item -->' for x in L)+'</ul>')
def N(s):
    s=s.upper().replace('Ñ','\0');s=''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').replace('\0','Ñ');return re.sub('[^A-ZÑ0-9]','',s)
INV={}
for f in glob.glob('/tmp/claude-tool-results/*/*.txt'):
    try: d=json.load(open(f))['data']
    except Exception: continue
    for x in d.get('items',[]) if isinstance(d,dict) else []:
        if 'title' in x and 'slug' in x: INV[x['slug']]=re.sub(r'(: preguntas con respuestas| con respuestas?|: 100 preguntas para jugar|: ¿quién soy\?|: test de práctica.*)','',x['title'])
MALAS='CULO PUTA PUTO TETA CACA PEDO COÑO POLLA PENE VERGA MIERD CONCHA PIJA JODE CAGA SEXO CHOTA NAZI FOLLA MARICA VAGINA ZORRA CHINGA CABRON PINCHE DICK'.split()
IMG=json.load(open('img.json')) if os.path.exists('img.json') else {}
it=[]
for k,d in S.items():
    o=[P(x,1) for x in d['intro']];m=IMG.get(k)
    if m: o.append(f'<!-- wp:image {{"id":{m["id"]},"sizeSlug":"full","linkDestination":"none"}} -->\n<figure class="wp-block-image size-full"><img src="{m["url"]}" alt="{html.escape(m["alt"])}" class="wp-image-{m["id"]}"/><figcaption class="wp-element-caption">{m["pie"]}</figcaption></figure>\n<!-- /wp:image -->')
    o.append(B('html','<script type="application/json" class="jugamos-sopa">'+json.dumps(d['json'],ensure_ascii=False)+'</script>'))
    V=d['json']['niveles'];a=set(map(N,V['medio']['palabras']));b=set(N(x) for x,_ in d['defs']);assert a==b,(k,a^b)
    o+=[H(d['h2']),P(d['lead']),UL([f'<strong>{x}:</strong> {y}' for x,y in d['defs']])]
    for t,x in d['cuerpo']: o.append({'h':H,'p':P}[t](x))
    for t in d['tests']: assert t in INV,t
    o+=[H('Sigue con el mismo tema'),P(d['rel']),P(d['fr']),'[enlaces_iluminados slug="{n}" itens="'+'|'.join(f'{t}:{INV[t]}' for t in d['tests'])+'" texto="{t}" estilo="lista" classe="wp-block-list" pendente="Próximamente"][/enlaces_iluminados]',H('Preguntas frecuentes')]
    for q,x in d['faq']: o+=[H3(q),P(x)]
    o.append(B('html','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',x)}} for q,x in d['faq']]},ensure_ascii=False)+'</script>'))
    if m: o.append(f'<!-- wp:paragraph {{"className":"jg-creditos ei-nao"}} -->\n<p class="jg-creditos ei-nao">Imagen: <a href="{html.escape(m["pagina"])}" target="_blank" rel="noopener">{html.escape(m["autor"])}</a>, {m["lic"]}, vía Wikimedia Commons. Recortada.</p>\n<!-- /wp:paragraph -->')
    c='\n\n'.join(o)+'\n';f=f'sopa{T}-{k}.html';open(f,'w').write(c)
    t=re.sub(r'<script.*?</script>|<!--.*?-->|<[^>]+>|\[/?enl.*?\]',' ',c,flags=re.S);todas=[]
    for n,v in V.items():
        W=[N(x) for x in v['palabras']];todas+=W
        mal=[(a,b) for a in W for b in W if a!=b and (a in b or a[::-1] in b)]
        assert not mal and len(W)==len(set(W))=={'facil':10,'medio':16,'dificil':20}[n] and max(map(len,W))<=v['lado'] and min(map(len,W))>3,(k,n,mal,len(W),[w for w in W if len(w)<4 or len(w)>v['lado']])
    s=d['seo'];print(k,len(re.findall(r'\w+',t)),'pal | SEO',len(s[0]),len(s[1]),'| rep',{w for w in todas if todas.count(w)>1},'| feas',[(w,b) for w in todas for b in MALAS if b in w or b in w[::-1]])
    assert len(s[0])<=60 and len(s[1])<=160
    it.append(dict(file=f,sha256=hashlib.sha256(c.encode()).hexdigest(),title=d['titulo'],slug=d['slug'],excerpt=d['exc'],status='future',date=d['fecha'],categories=[d['cat']],seo_title=s[0],seo_description=s[1],focus_keyword=s[2]))
json.dump({'items':it},open(f'sopa{T}-manifest.json','w'),ensure_ascii=False)
# grupos de 3 para importar, y copias sin enlaces ni créditos para compare-ngrams
for i in range(0,len(it),3): json.dump({'items':it[i:i+3]},open(f'sopa{T}-m{i//3+1}.json','w'),ensure_ascii=False)
for x in it:
    s=open(x['file']).read();s=re.sub(r'\[enlaces_iluminados.*?\[/enlaces_iluminados\]','',s,flags=re.S);s=re.sub(r'<p class="jg-creditos.*?</p>','',s,flags=re.S);open('ngr'+x['file'][4:],'w').write(s)
