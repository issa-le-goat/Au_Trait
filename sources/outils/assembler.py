"""Reunit les listes verifiees dans problemes-2.json.  python3 outils/assembler.py <dossier> <stockfish.js>"""
import sys,os,json,re,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import types_problemes as T
W=sys.argv[1];lis=lambda n:json.load(open(W+'/'+n));A=[p for v in lis('sortie.json').values() for p in v]+lis('sortie-facile.json')['facile']+lis('sortie-pat.json')+lis('sortie-patroi.json')
src=open('outils/courts.py').read();esp={};exec(src[:src.index('n = 0\n')].replace("D = json.load(open(F))","D=[]"),esp)
e=T.Moteur()
for r,f,m,_,i,t in lis('pat2.json'):
    mv=m.split()[:i+1];pr=T.pat(e,(r,f,' '.join(mv)))
    if pr:A.append(pr)
e.d('quit')
for p in A:
    p.pop('_t',None)
    if not p['court']:p['court']=esp['court'](p)
    if not p['court']:p.pop('court')
    p['s']=[[a,b.strip()] for a,b in p['s']]
A+=lis('celebres2.json');vu=set();O=[]
for p in sorted(A,key=lambda p:p.get('r') or 9999):
    k=T.cle(p['fen'])
    if (k in T.vus and not p.get('soft')) or k in vu or p['id'] in T.ids:print('doublon',p['id']);continue
    vu.add(k);O.append(p)
json.dump(O,open('../problemes-2.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(O),collections.Counter(p['c'] for p in O),collections.Counter((p.get('r') or 0)//400*400 for p in O),os.path.getsize('../problemes-2.json'))
