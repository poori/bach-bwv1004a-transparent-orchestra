"""Checks on the finished orchestration (out/timeline.json).  Exit status 1 if a hard check fails.
Hard: every note of Bach's sounds; every part is in range; natural brass and drums play only open notes.
Review lists (for the ear and eye): semitone clashes with added notes, notes foreign to the harmony, parallels."""
from core import *
import json, os, sys
from collections import defaultdict
V='-v' in sys.argv
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out')
TL=json.load(open(os.path.join(OUT,'timeline.json')))
H=load_harmony(); SV=load_source(); SRC=[n for v in SV.values() for n in v]
fail=0
def nm(m): return ['c','cis','d','es','e','f','fis','g','gis','a','bes','b'][m%12]+str(m//12-1)
P={}
for k,L in TL.items():
    out=[]
    for n in L:
        t,d=F(n['t']),F(n['d'])
        if out and out[-1]['tie'] and out[-1]['e']==t and out[-1]['p']==n['p']: out[-1]['e']=t+d; out[-1]['tie']=n['tie']; continue
        out.append(dict(t=t,e=t+d,p=n['p'],src=n['src'],o=n['o'],tie=n['tie']))
    P[k]=out
# coverage
on=defaultdict(set); onx=defaultdict(set)
for k,L in P.items():
    for n in L:
        for m in n['p']: on[n['t']].add(m%12); onx[n['t']].add(m)
def held(t,m): return any(n['t']<t<n['e'] and any(q%12==m%12 for q in n['p']) for L in P.values() for n in L)
miss=[];tot=ex=hd=0
for n in SRC:
    for m,_ in n.p:
        tot+=1; ex+= m in onx[n.t]
        if any(m%12 in on[n.t+i*F(1,32)] for i in range(4)): continue
        if held(n.t,m): hd+=1
        else: miss.append((bar_of(n.t),float((n.t%BAR)*4+1),nm(m)))
print(f'[coverage] {tot-len(miss)} of {tot} of Bach\'s notes present: {tot-len(miss)-hd} struck at their onset, {hd} repeated notes held instead ({ex} at his octave). Missing: {miss}'); fail+=len(miss)
RANGE={'fl1':(62,91),'fl2':(62,88),'ob1':(60,86),'ob2':(60,86),'bn':(34,67),'v1':(55,96),'v2':(55,93),'va':(48,79),'vc':(36,69),'cb':(38,62)}
for k,L in P.items():
    if k in NATURAL: bad=[(bar_of(n['t']),nm(m)) for n in L for m in n['p'] if m not in NATURAL[k]]
    else: lo,hi=RANGE[k]; bad=[(bar_of(n['t']),nm(m)) for n in L for m in n['p'] if not lo<=m<=hi]
    if bad: print('[range]',k,bad); fail+=1
# clashes and foreign notes
cl=defaultdict(set); fo=defaultdict(set)
ALL=[(k,n) for k,L in P.items() for n in L]
bybar=defaultdict(list)
for k,n in ALL:
    for b in range(bar_of(n['t']),bar_of(n['e']-F(1,64))+1): bybar[b].append((k,n))
for b,LL in bybar.items():
    for k,n in LL:
        if n['src']: continue
        for k2,n2 in LL:
            if k2==k: continue
            ov=min(n['e'],n2['e'])-max(n['t'],n2['t'])
            if ov<F(1,8): continue
            for m in n['p']:
                for m2 in n2['p']:
                    if (m-m2)%12 in(1,11): cl[b].add((float(max(n['t'],n2['t'])-bstart(b))*4+1,*sorted([k+' '+nm(m),k2+' '+nm(m2)+('*' if n2['src'] else '')])))
        # foreign
        for t0,t1,c in H:
            if t1<=n['t'] or t0>=n['e'] or c.rest: continue
            ov=min(n['e'],t1)-max(n['t'],t0)
            if ov>=F(1,8):
                for m in n['p']:
                    if m%12 not in c.pcs and m%12!=pc(c.bass) and bar_of(max(t0,n['t']))==b: fo[b].add((round(float(max(n['t'],t0)-bstart(b))*4+1,2),k+' '+nm(m),c.tok))
print('[clash] bars with an added note a semitone from another part for an eighth or more:',sorted(cl))
if V:
    for b in sorted(cl): print('  ',b,sorted(cl[b]))
    print('[foreign]'); 
    for b in sorted(fo): print('  ',b,sorted(fo[b]))
# parallels between genuinely different lines
def top(n): return max(n['p'])
par=[]
keys=list(P)
times=sorted({n['t'] for _,n in ALL})
def line(k): return P[k]
for i,a in enumerate(keys):
    for c in keys[i+1:]:
        if a in('timp',) or c in('timp','cb') : continue
        A={n['t']:n for n in P[a]}; C={n['t']:n for n in P[c]}
        com=sorted(set(A)&set(C))
        for t in com:
            n,m=A[t],C[t]
            if n['o']==m['o'] and n['o'].split(':')[0]=='H' or (n['src'] and m['src']): continue
            pa=[x for x in P[a] if x['e']==t]; pc_=[x for x in P[c] if x['e']==t]
            if not pa or not pc_: continue
            x,y=top(pa[0]),top(pc_[0]); x2,y2=top(n),top(m)
            if x==x2 or y==y2 or (x2-x)*(y2-y)<=0: continue
            iv=(x-y)%12
            if iv in(0,7) and (x2-y2)%12==iv:
                if iv==0 or iv==7:
                    B0=bstart(bar_of(t)); same=[q for q in com if B0-BAR<=q<B0+2*BAR]
                    if sum((top(A[q])-top(C[q]))%12==0 for q in same)>=0.6*len(same): continue   # a doubling, not two voices
                par.append((bar_of(t),round(float(t%BAR)*4+1,2),{0:'8ves',7:'5ths'}[iv],f'{a}/{c}',f'{nm(x)}-{nm(x2)} / {nm(y)}-{nm(y2)}'))
g=defaultdict(list)
for p in par: g[p[0]].append(p[1:])
print('[parallels] by bar:',{b:len(x) for b,x in sorted(g.items())})
if V:
    for b in sorted(g): print('  ',b,g[b])
sys.exit(1 if fail else 0)
