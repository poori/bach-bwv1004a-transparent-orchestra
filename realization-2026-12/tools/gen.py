"""Turns music.py + Bach's source into LilyPond parts (parts.ily) and a timeline (out/timeline.json)."""
from core import *
import core, json, os, re, sys
from music import SECTIONS, B, DYN, MARKS, TEXT
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','out'); os.makedirs(OUT,exist_ok=True)
SV=load_source()
ALLSRC=sorted([n for v in SV.values() for n in v],key=lambda n:n.t)
def notes_in(v,b):
    a,e=bstart(b),bstart(b+1); return [n for n in SV[v] if a<=n.t<e]
def ranks(b):
    r=[]
    for v in (1,2,3,4):
        ns=notes_in(v,b)
        if ns:
            w=sum(n.d for n in ns); r.append((sum(max(m for m,_ in n.p)*n.d for n in ns)/w,v))
    return [v for _,v in sorted(r,reverse=True)]
def arp(b):
    out=[]; a=bstart(b)
    for k in range(6):
        t=a+k*F(1,8)
        st=[n for n in ALLSRC if t<=n.t<t+F(1,8)]
        if any(n.d<F(1,8) for n in st): out+=st; continue
        snd=sorted({p for n in ALLSRC if n.t<=t<n.e for p in n.p})
        if not snd: continue
        if len(snd)==1: out.append(N(t,F(1,8),[snd[0]],src=True)); continue
        if len(snd)==2: pat=[snd[0],snd[1],snd[0],snd[1]]
        elif len(snd)==3: pat=[snd[1],snd[0],snd[2],snd[0]]
        else:
            s4=snd[-4:]; pat=s4 if k%2==0 else [s4[2],s4[1],s4[2],s4[3]]
        for i,p in enumerate(pat): out.append(N(t+i*F(1,32),F(1,32),[p],src=True))
    return out
def bach(spec,b):
    if spec=='all': return [n for v in (1,2,3,4) for n in notes_in(v,b)]
    if spec=='arp': return arp(b)
    if spec[0]=='v': return notes_in(int(spec[1]),b)
    if b==89: return [N(bstart(b),F(3,4),[(81,'a')] if spec=='r1' else [(65,'f')],src=True)]   # Bach's bar 89 is already an arpeggio
    r=ranks(b); i=int(spec[1])-1
    return notes_in(r[i],b) if i<len(r) else []
TOK=re.compile(r"^(r|R|[a-g](?:isis|is|eses|es|s)?)([',]*)(\d+)?(\.)?([-.>~()\\a-z]*)$")
def parse(txt,a,b,who):
    bars=[x.split() for x in txt.split('|')]
    assert len(bars)==b-a+1,(who,a,len(bars))
    out=[]; dur=F(1,4)
    for k,toks in enumerate(bars):
        bar=a+k; t=bstart(bar); 
        P=[]
        for tk in toks:
            m=TOK.match(tk); assert m,(who,bar,tk); P.append([m.group(i) for i in range(1,6)])
        for i,(nm,octv,d,dot,rest) in enumerate(P):
            if nm=='R': t+=BAR; continue
            stac='.' in rest
            if d:
                dur=F(1,int(d))
                if dot:
                    nx=P[i+1][2] if i+1<len(P) else None
                    if d in('2','4') or nm=='r' or (d=='8' and nx in('16','32')): dur=dur*3/2
                    else: stac=True
            elif dot: stac=True
            if nm!='r':
                st,al=NAMES[nm]; o=octv.count("'")-octv.count(',')
                n=N(t,dur,[(48+12*o+SEMI[st]+al,nm)],1 if '(' in rest else 0,1 if ')' in rest else 0)
                n.art=('-.' if stac else '')+('--' if '-' in rest else '')+('->' if '>' in rest else '')
                n.tie='~' in rest
                out.append(n)
            t+=dur
        assert t==bstart(bar+1),(who,bar,'bar length',str((t-bstart(bar))*4),' '.join(toks))
    return out

TL={k:[] for k in INST}; ORIGIN={}   # ORIGIN[(inst,bar)] = what it plays: text / Bach spec
warn=[]
for a,b,idea,parts in SECTIONS:
    def resolve(i):
        x=parts[i]
        return resolve(x[1:]) if isinstance(x,str) and x[0]=='=' else (x,i)
    for inst in parts:
        x,root=resolve(inst)
        lo,hi=INST[inst][4],INST[inst][5]
        if isinstance(x,B):
            ns=[]
            for bar in range(a,b+1):
                for n in bach(x.spec,bar):
                    m=N(n.t,n.d,[(p+x.shift,nm) for p,nm in n.p],n.ss,n.se,n.art,True); ns.append(m)
                ORIGIN[(inst,bar)]='B:'+x.spec+(str(x.shift) if x.shift else '')
        else:
            ns=parse(x,a,b,inst)
            for bar in range(a,b+1): ORIGIN[(inst,bar)]='H:'+root
        for n in ns:
            q=[]
            for p,nm in n.p:
                p0=p
                while p<lo: p+=12
                while p>hi: p-=12
                if p!=p0: warn.append((inst,bar_of(n.t),nm,'moved by octave'))
                q.append((p,nm))
            n.p=q
        TL[inst]+=ns
S=Score(); S.tl=TL
ties={k:[(n.t,n.p) for n in L if n.tie] for k,L in TL.items()}
S.clean(); TL=S.tl
if warn: print('octave moves:',warn)
for k,L in TL.items():
    for n in L:
        if n.t>=bstart(257): n.art='\\fermata'

# ---- dynamics
def at(bb): return bstart(bb[0])+F(bb[1]-1)/4
DL=sorted([(at(k),v) for k,v in DYN],key=lambda x:x[0]); END=bstart(258)
LEV={'pp':.22,'p':.34,'mp':.46,'mf':.6,'f':.76,'ff':.92}
def val(v,i): return v.get(i,v.get('*')) if isinstance(v,dict) else v
def level(i,t):
    cur='mf'; 
    for k,(tt,v) in enumerate(DL):
        if tt>t: break
        x=val(v,i)
        if x in '<>':
            t2,v2=DL[k+1]; y=val(v2,i)
            if t<t2 and y in LEV:
                l0=LEV[cur]; l1=LEV[y]
                if x=='<': l1=max(l1,l0+.12)
                else: l1=min(l1,l0-.10)
                return l0+(l1-l0)*float((t-tt)/(t2-tt))
        else: cur=x
    return LEV[cur]
for i,L in TL.items():
    cur=None; lastend=None; placed={}
    prev_hair=False
    for k,(tt,v) in enumerate(DL):
        t2=DL[k+1][0] if k+1<len(DL) else END
        x=val(v,i); W=[n for n in L if tt<=n.t<t2]
        if x in '<>':
            pre=[n for n in L if n.t<tt and n.e>=tt-BAR]
            if len(W)>=2 and W[-1].t>W[0].t and W[0].t-tt<BAR and cur is not None:
                W[0].post+='\\'+x; prev_hair=True
                nxt=next((n for n in L if n.t>=t2),None)
                y=val(DL[k+1][1],i) if k+1<len(DL) else None
                if not(nxt and nxt.t<t2+F(1,2) and y in LEV): W[-1].post+='\\!'
            continue
        if not W: cur=x if cur is None else cur; 
        if not W: pend=x; cur='~'+x; prev_hair=False; continue
        if x!=cur or prev_hair: W[0].post+='\\'+x
        cur=x; prev_hair=False
    # restate the dynamic after two or more bars of rest
    lvl=None; last=None
    for n in L:
        m=re.search(r'\\\\(pp|p|mp|mf|ff|f)(?![a-z])',n.post)
        if m: lvl=m.group(1)
        elif lvl and last is not None and n.t-last>=2*BAR and '\\' not in n.post: n.post+='\\'+lvl
        last=n.e
for (i,bar),txt in TEXT.items():
    n=next((n for n in TL[i] if n.t>=bstart(bar)),None)
    if n: n.post+='^\\markup \\italic "%s"'%txt

# horns and trumpets share a staff: print a dynamic once when both players have it
for a,b in (('hn1','hn2'),('tp1','tp2')):
    A={n.t:n.post for n in TL[a]}
    hair=False
    for n in TL[b]:
        if n.t in A:
            solo_open = '\\!' if hair else ''
            n.post = solo_open; hair=False
        else: hair = ('\\<' in n.post or '\\>' in n.post) or (hair and not re.search(r'\\\\(!|pp|p|mp|mf|ff|f)',n.post))
# ---- output
VAR={'fl1':'fluteOne','fl2':'fluteTwo','ob1':'oboeOne','ob2':'oboeTwo','bn':'bassoon','hn1':'hornOne','hn2':'hornTwo','tp1':'trumpetOne','tp2':'trumpetTwo','timp':'timpani','v1':'violinOne','v2':'violinTwo','va':'viola','vc':'cello','cb':'continuo'}
with open(os.path.join(HERE,'..','parts.ily'),'w') as f:
    f.write('% Generated by tools/gen.py from tools/music.py. Edit music.py, not this file.\n\\version "2.24.0"\n\n')
    for inst,var in VAR.items():
        f.write(f'{var} = {{\n'); 
        for bar,x in enumerate(render_part(TL[inst]),1):
            if bar==132 and inst in('v1','v2','va','vc'): x+=' \\breathe'
            f.write(f'  {x} | % {bar}\n')
        f.write('}\n\n')
    f.write('marks = {\n'); prev=1
    for bar,txt in MARKS:
        if bar>prev: f.write(f'  s2.*{bar-prev}\n')
        if bar>1: f.write('  \\mark \\default\n')
        if txt: f.write('  '+txt+'\n')
        prev=bar
    f.write(f'  s2.*{258-prev}\n}}\n')
json.dump({k:[dict(t=str(n.t),d=str(n.d),p=[m for m,_ in n.p],src=n.src,art=n.art,lev=round(level(k,n.t),3),lev2=round(level(k,n.e-F(1,64)),3),ss=n.ss,se=n.se,tie=bool(n.tie),o=ORIGIN.get((k,bar_of(n.t)),'')) for n in L] for k,L in TL.items()},open(os.path.join(OUT,'timeline.json'),'w'))
print('notes:',sum(len(L) for L in TL.values()),' bars each part plays:',{k:len({bar_of(n.t) for n in L}) for k,L in TL.items()})
