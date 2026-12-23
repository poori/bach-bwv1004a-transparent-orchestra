"""Reads the extracted source events (see extract_source.py)."""
from fractions import Fraction as F
import re, os
EVENTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'events')
STEPS='cdefgab'
SEMI=[0,2,4,5,7,9,11]
class Note:
    __slots__=('t','d','oct','step','alt','arts','voice','chord')
    def __init__(s,t,d,o,st,al,arts,voice): s.t,s.d,s.oct,s.step,s.alt,s.arts,s.voice=t,d,o,st,al,arts,voice
    @property
    def midi(s): return 60+12*s.oct+SEMI[s.step]+int(s.alt*2)   # octave 0 = c (below middle c)= midi 48
    @property
    def name(s): return STEPS[s.step]+{0:'',F(1,2):'is',F(-1,2):'es'}[s.alt]
    def ly(s,shift=0):
        o=s.oct+shift+1  # ly: c' is octave 0 in guile -> c' ; guile octave -1 = c
        return s.name+("'"*o if o>0 else ","*(-o))
def fr(x):
    a,b=x.split('/'); return F(int(a),int(b))
def load():
    voices={}
    for v in (1,2,3,4):
        L=[]
        for line in open(os.path.join(EVENTS, f'v{v}.ev')):
            p=line.split(None,4)
            if p[0]=='N':
                o,st,al=p[3].split(','); 
                L.append(Note(fr(p[1]),fr(p[2]),int(o),int(st),F(al),p[4].strip() if len(p)>4 else '',v))
            elif p[0]=='C':
                m=re.match(r'C (\S+) (\S+) \((.*?)\) \((.*)\)',line)
                for ps in m.group(3).split():
                    o,st,al=ps.split(',')
                    L.append(Note(fr(m.group(1)),fr(m.group(2)),int(o),int(st),F(al),m.group(4),v))
        voices[v]=L
    return voices
def bar_start(n): return F(0) if n==1 else F(1,2)+(n-2)*F(3,4)
def bar_of(t): return 1 if t<F(1,2) else int((t-F(1,2))/F(3,4))+2
