"""Core data model: source loading, harmony map, instrument timelines, LilyPond rendering."""
from fractions import Fraction as F
import re, itertools
from model import load as _load, STEPS, SEMI
import chords as _ch

Q = F(1,4); BAR = F(3,4)
def bstart(n): return (n-1)*BAR          # bar 1 is written as a full bar with a quarter rest
def bar_of(t): return int(t/BAR)+1

NAMES = {}
for i,s in enumerate(STEPS):
    for suf,al in (('',0),('is',1),('es',-1)):
        NAMES[s+suf] = (i,al)
NAMES['es']=(2,-1); NAMES['as']=(5,-1)
def pc(name):
    st,al = NAMES[name]; return (SEMI[st]+al) % 12
def ly_pitch(midi,name):
    st,al = NAMES[name]
    o = (midi-al-SEMI[st])//12 - 4      # midi 48 = c (ly 'c'), 60 = c'
    assert (midi-al-SEMI[st])%12==0,(midi,name)
    return name + ("'"*o if o>0 else ","*(-o))

class N:   # a sounding event on one instrument
    __slots__=('t','d','p','ss','se','art','src','pre','post','tie')
    def __init__(s,t,d,p,ss=0,se=0,art='',src=False):
        s.t,s.d,s.p,s.ss,s.se,s.art,s.src=t,d,list(p),ss,se,art,src; s.pre='';s.post='';s.tie=False
    @property
    def e(s): return s.t+s.d

# ---------- source ----------
def load_source():
    V=_load(); out={}
    for v,L in V.items():
        ev={}
        for n in L:
            t=n.t+Q
            name=n.name
            k=(t,n.d)
            if k not in ev: ev[k]=N(t,n.d,[],src=True)
            ev[k].p.append((n.midi,name))
            a=n.arts
            if 'SlurEvent-1' in a: ev[k].ss=1
            if re.search(r'SlurEvent1',a): ev[k].se=1
            if 'trill' in a: ev[k].art='\\trill'
            if 'fermata' in a: ev[k].art='\\fermata'
        out[v]=sorted(ev.values(),key=lambda x:x.t)
    return out

# ---------- harmony ----------
QUAL={'':[(2,4),(4,7)],'m':[(2,3),(4,7)],'7':[(2,4),(4,7),(6,10)],'m7':[(2,3),(4,7),(6,10)],
      'o':[(2,3),(4,6)],'o7':[(2,3),(4,6),(6,9)],'h':[(2,3),(4,6),(6,10)],'M7':[(2,4),(4,7),(6,11)],'5':[(4,7)]}
def spell(root,dstep,semi):
    st,al=NAMES[root]; s2=(st+dstep)%7
    target=(SEMI[st]+al+semi)%12
    a=(target-SEMI[s2]+6)%12-6
    return STEPS[s2]+{0:'',1:'is',-1:'es'}[a]
class Chord:
    def __init__(s,tok):
        m=re.match(r'(\[[^\]]*\]|[a-z]+(?:\.[a-zA-Z0-9]+)?)(?:/([a-z]+))?$',tok); assert m,tok
        c,b=m.group(1),m.group(2)
        s.tok=tok; s.rest=False; s.seventh=None; s.third=None; s.lead=None
        if c=='r': s.rest=True; s.names=[]; s.bass=None; s.pcs=set(); return
        if c[0]=='[':
            s.names=c[1:-1].split(','); s.root=s.names[0]
        else:
            r,_,q=c.partition('.'); s.root=r
            s.names=[r]+[spell(r,d,x) for d,x in QUAL[q]]
            s.third=s.names[1] if q!='5' else None
            if q in('7','m7','o7','h','M7'): s.seventh=s.names[-1]
            if q in('7',''): s.lead=s.names[1] if q=='7' else None
        s.bass=b or s.root
        s.pcs={pc(n) for n in s.names}
def load_harmony():
    H=[]   # (t0,t1,Chord)
    for b in range(1,258):
        t=bstart(b)
        for tok in _ch.RAW[b].split():
            c,_,d=tok.rpartition(':'); d=F(d)/4
            H.append((t,t+d,Chord(c))); t+=d
        assert t==bstart(b+1),b
    return H
def chord_at(H,t):
    lo,hi=0,len(H)-1
    while lo<hi:
        mid=(lo+hi+1)//2
        if H[mid][0]<=t: lo=mid
        else: hi=mid-1
    return H[lo][2]

# ---------- instruments ----------
INST = {  # key: (long name, short, clef, midi instrument, lo, hi)
 'fl1':('Flauto traverso I','Fl. I','treble','flute',62,91),
 'fl2':('Flauto traverso II','Fl. II','treble','flute',62,91),
 'ob1':('Oboe I','Ob. I','treble','oboe',60,86),
 'ob2':('Oboe II','Ob. II','treble','oboe',60,86),
 'bn':('Fagotti','Fg.','bass','bassoon',34,67),
 'hn1':('Corno I','',None,'french horn',50,76),'hn2':('Corno II','',None,'french horn',50,76),
 'tp1':('Tromba I','',None,'trumpet',62,86),'tp2':('Tromba II','',None,'trumpet',62,86),
 'timp':('Timpani','Timp.','bass','timpani',45,50),
 'v1':('Violino I','Vl. I','treble','string ensemble 1',55,96),
 'v2':('Violino II','Vl. II','treble','string ensemble 1',55,96),
 'va':('Viola','Va.','alto','string ensemble 1',48,81),
 'vc':('Violoncello','Vc.','bass','string ensemble 1',36,69),
 'cb':('Violone e Continuo','Cont.','bass','contrabass',38,62),
}
NATURAL={'hn1':[62,66,69,74,76],'hn2':[50,57,62,64,66,69],
         'tp1':[74,76,78,79,81,83,86],'tp2':[62,66,69,74,76,78],'timp':[45,50]}
PADRANGE={'v1':(62,84),'v2':(57,76),'va':(50,69),'ob1':(65,84),'ob2':(60,79),'fl1':(72,91),'fl2':(67,86),
          'bn':(41,62),'hn1':(62,76),'hn2':(50,69),'tp1':(74,86),'tp2':(62,78),'vc':(43,64)}

class Score:
    def __init__(s):
        s.tl={k:[] for k in INST}
    def bar_busy(s,inst,b):
        a,e=bstart(b),bstart(b+1)
        return any(n.t<e and n.e>a for n in s.tl[inst])
    def add(s,inst,n):
        s.tl[inst].append(n)
    def clean(s):
        for k,L in s.tl.items():
            L.sort(key=lambda n:(n.t,-n.d))
            out=[]
            for n in L:
                if out and n.t<out[-1].e:
                    if n.t==out[-1].t:
                        # merge simultaneous into chord with min duration
                        o=out[-1]; o.d=min(o.d,n.d)
                        for p in n.p:
                            if p not in o.p: o.p.append(p)
                        o.ss|=n.ss; o.se|=n.se
                        continue
                    out[-1].d=n.t-out[-1].t
                out.append(n)
            # slur sanity: keep only balanced, adjacent-safe slurs
            open_i=None
            for i,n in enumerate(out):
                if n.se and open_i is None: n.se=0
                if n.se and open_i is not None:
                    # all notes between must be contiguous
                    ok=all(out[j].e==out[j+1].t for j in range(open_i,i))
                    if not ok: out[open_i].ss=0; n.se=0
                    open_i=None
                if n.ss:
                    if open_i is not None: out[open_i].ss=0
                    open_i=i
            if open_i is not None: out[open_i].ss=0
            s.tl[k]=out

# ---------- rendering ----------
VALS=[F(3,4),F(1,2),F(3,8),F(1,4),F(3,16),F(1,8),F(3,32),F(1,16),F(3,64),F(1,32),F(1,64)]
DSTR={F(3,4):'2.',F(1,2):'2',F(3,8):'4.',F(1,4):'4',F(3,16):'8.',F(1,8):'8',F(3,32):'16.',F(1,16):'16',F(3,64):'32.',F(1,32):'32',F(1,64):'64'}
def split_dur(p,d):
    """split duration d starting at in-bar position p into notatable values"""
    out=[]
    while d>0:
        for v in VALS:
            if v>d: continue
            base = v if v.numerator==1 else v*F(2,3)
            if p % base: continue
            onbeat = (p % Q)==0
            if not onbeat and (p % Q)+v > Q: continue
            if v==F(3,8) and p==F(1,2): continue
            if v==F(1,2) and p==Q and False: continue
            out.append(v); p+=v; d-=v; break
        else:
            raise ValueError((p,d))
    return out
def pitch_str(n):
    ps=sorted(n.p)
    if len(ps)==1: return ly_pitch(*ps[0])
    return '<'+' '.join(ly_pitch(*p) for p in ps)+'>'
def render_span(items,a,e,scale=1):
    """items within [a,e) -> tokens, filling rests. scale for tuplets."""
    out=[];t=a
    def rest(p,d):
        p=(p-a)*scale if scale!=1 else p% BAR; d=d*scale
        while d>0:
            for v in (F(1,4),F(1,8),F(1,16),F(1,32),F(1,64)):
                if v<=d and p%v==0: break
            out.append('r'+DSTR[v]); p+=v; d-=v
    for n in items:
        if n.t>t: rest(t,n.t-t)
        vs=split_dur((n.t-a)*scale if scale!=1 else n.t%BAR, n.d*scale)
        ps=pitch_str(n)
        for i,v in enumerate(vs):
            s=n.pre if i==0 else ''
            s+=ps+DSTR[v]
            if i<len(vs)-1 or n.tie: s+='~'
            if i==0:
                s+=n.post+n.art
                if n.ss: s+='('
            if i==len(vs)-1 and n.se: s+=')'
            out.append(s)
        t=n.e
    if t<e: rest(t,e-t)
    return out
def binary(x): return (x*64).denominator==1
def render_bar(items,b):
    a,e=bstart(b),bstart(b+1)
    items=[n for n in items if a<=n.t<e]
    if not items: return 'R2.'
    for n in items:
        assert n.e<=e,(b,n.t,n.d)
    if all(binary(n.t) and binary(n.d) for n in items):
        return ' '.join(render_span(items,a,e))
    # tuplet handling per eighth slot
    out=[]
    k=a
    plain=[]
    def flush(upto):
        nonlocal plain,k0
        if upto>k0: out.extend(render_span(plain,k0,upto))
        plain=[]
    k0=a
    slot=F(1,8)
    t=a
    while t<e:
        sl=[n for n in items if t<=n.t<t+slot]
        if any(not(binary(n.t) and binary(n.d)) for n in sl):
            flush(t)
            assert all(n.e<=t+slot for n in sl),(b,)
            out.append('\\tuplet 3/2 { '+' '.join(render_span(sl,t,t+slot,scale=F(3,2)))+' }')
            k0=t+slot
        else:
            plain.extend(sl)
        t+=slot
    flush(e)
    return ' '.join(out)
def render_part(items,bars=257):
    return [render_bar(items,b) for b in range(1,bars+1)]
