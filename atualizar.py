"""Atualiza data/*.json a partir da base aberta github.com/eitchtee/loterias.json (MIT)."""
import json,datetime,os,urllib.request
S='https://raw.githubusercontent.com/eitchtee/loterias.json/main/data/'
os.makedirs('data',exist_ok=True)
R={'mega-sena':(6,1,60),'lotofacil':(15,1,25),'quina':(5,1,80),'lotomania':(20,0,99),'dupla-sena':(6,1,50),'timemania':(7,1,80),'dia-de-sorte':(7,1,31),'mais-milionaria':(6,1,50),'super-sete':(7,0,9)}
for k,(q,lo,hi) in R.items():
    d=json.load(urllib.request.urlopen(S+k+'.json',timeout=60)); out=[];prev=0;gaps=[];bad=[]
    for r in d:
        dt=datetime.datetime.strptime(r['data'],'%d/%m/%Y').strftime('%Y-%m-%d')
        sets=[r['resultado']] if 'resultado' in r else [r['resultado_1'],r['resultado_2']]
        sets=[[int(x) for x in s] for s in sets]
        for s in sets:
            if len(s)!=q or any(not lo<=x<=hi for x in s) or (k!='super-sete' and len(set(s))!=q): bad.append(r)
        if k!='super-sete': sets=[sorted(s) for s in sets]
        row=[int(r['concurso']),dt,sets[0]]
        if len(sets)>1: row.append(sets[1])
        if 'trevos' in r: row.append([int(x) for x in r['trevos']])
        if 'time_do_coracao' in r: row.append(r['time_do_coracao'].strip().replace(' /','/'))
        if row[0]!=prev+1: gaps.append((prev,row[0]))
        prev=row[0]; out.append(row)
    if bad: print(k,'BAD',len(bad),bad[:3])
    out=[o for o,r in zip(out,d) if r not in bad]
    f='data/'+k+'.json'
    if os.path.exists(f) and len(out)<len(json.load(open(f))): raise SystemExit(k+': base menor que a atual, nada alterado')
    open('data/'+k+'.json','w').write('[\n'+',\n'.join(json.dumps(o,separators=(',',':'),ensure_ascii=False) for o in out)+'\n]')
    print(k,len(out),out[-1][:2],'gaps',gaps[:5])
