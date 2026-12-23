"""Orchestral mock-up from out/timeline.json with the CC0 VSCO 2 Community Edition samples.
python3 tools/samples.py <VSCO-2-CE folder> samples.json      (once: measures the samples)
python3 tools/render_audio.py <VSCO-2-CE folder> samples.json out.wav [firstbar lastbar]"""
import sys,json,os,numpy as np,soundfile as sf
from fractions import Fraction as F
from scipy.signal import oaconvolve,butter,sosfilt
R,IDX,OUTF=sys.argv[1:4]; B0,B1=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (1,257)
HERE=os.path.dirname(os.path.abspath(__file__)); SR=44100; rng=np.random.default_rng(1004)
TL=json.load(open(os.path.join(HERE,'..','out','timeline.json'))); I=json.load(open(IDX))
# ---- tempo: quarter = bpm from bar n; each variation relaxes slightly into the next
TEMPO=[(1,57),(25,58.5),(57,60),(77,59),(105,60),(113,61),(121,53),(126,55),(129,53),(131,50),(133,46),(137,47),(141,48.5),(145,50),(149,53),(157,56),(161,58),(169,60),(177,57),(185,57),(193,58),(201,54),(209,51),(213,53),(217,56),(229,57),(237,58),(241,60),(249,53),(253,49)]
# only structural joints relax; inside each part the line runs on
RIT={76:.03,88:.06,120:.07,124:.10,130:.03,131:.06,132:.26,148:.03,176:.07,200:.05,208:.24,216:.03,228:.04,248:.14,254:.05,255:.10,256:.30}
BREATH={132:.75,208:.35}          # seconds of silence after the bar
# the long line, in dB on top of the written dynamics: one summit in each part
ARC=[(1,0),(8,0),(9,-1),(49,-.5),(77,-.5),(89,-1),(113,.8),(121,.3),(126,1.2),(129,.8),(132,0),(133,-3.2),(137,-2.2),(141,-1),(145,.2),(149,1),(153,-.5),(161,0),(177,-.3),(185,-1),(201,1.2),(208,.8),(209,-1.5),(225,0),(237,.3),(249,1),(253,-.5),(257,-2)]
MUTE=(133,148)
def arc(q):
    b=q/3+1; return float(np.interp(b,[x for x,_ in ARC],[y for _,y in ARC]))+.9*np.sin(np.pi*(((b-1)%4)/4))-.45
def bpm(x):   # x in quarters from the start
    bar=int(x//3)+1; pos=(x%3)/3; b=[q for n,q in TEMPO if n<=bar][-1]
    r=RIT.get(bar,0); return b*(1-r*pos**1.5)*(1-.012*(bar%4==1)*(pos<.34))
G=np.arange(0,257*3+13)/1.0; step=1/24; X=np.arange(0,257*3+12,step); T=np.concatenate([[0],np.cumsum([60/bpm(min(x+step/2,770.9))*step for x in X])])
def sec(q,end=False):
    i=q/step; k=int(i); extra=sum(v for b,v in BREATH.items() if q>b*3 or (q==b*3 and not end))
    return T[k]+(T[min(k+1,len(T)-1)]-T[k])*(i-k)+extra
t00=sec((B0-1)*3); END=sec(B1*3)-t00+5
# ---- samples
RAW={}
def raw(f):
    if f not in RAW: RAW[f]=sf.read(os.path.join(R,f),always_2d=True,dtype='float32')[0]
    return RAW[f]
def true(a):
    if 'tp' in a: return a['tp']
    base=a['g']+12; d=((a['p']-a['g']+.5)%1)-.5; a['tp']=base+(d if abs(d)<.45 else 0); return a['tp']
timp=[]
for a in I['timp']:
    x=raw(a['f']).mean(1)[a['on']+2000:a['on']+2000+44100]; S=np.abs(np.fft.rfft(x*np.hanning(len(x)),4*SR)); lo,hi=60*4,200*4; f=(lo+S[lo:hi].argmax())/4; a['tp']=69+12*np.log2(f/440)
CACHE={}; LP=butter(1,1500,'low',fs=SR,output='sos')
def shifted(a,m,need):
    k=(a['f'],m)
    if len(CACHE)>220: CACHE.clear()
    if k in CACHE and len(CACHE[k][0])>=need: return CACHE[k]
    r=2**((m-true(a))/12); x=raw(a['f']); s0=max(0,a['on']-150); n=min(int(need*1.3)+SR//2,int((len(x)-s0-2)/r)); 
    pos=s0+np.arange(n)*r; i=pos.astype(np.int64); fr=(pos-i).astype(np.float32)[:,None]; y=x[i]*(1-fr)+x[i+1]*fr
    y=y/max(a['rms'],1e-5)*.05; CACHE[k]=(y,int((a['att']-s0)/r)); return CACHE[k]
def pick(setn,m,lev,alt=0):
    L=I[setn]; vs=sorted({a['v'] for a in L}); v=vs[min(len(vs)-1,int(lev*len(vs)*1.05))] if len(vs)>1 else vs[0]
    C=sorted([a for a in L if a['v']==v],key=lambda a:abs(true(a)-m)); near=[a for a in C if abs(true(a)-m)<=abs(true(C[0])-m)+.6]
    if alt==1 and len(C)>len(near): near=C[len(near):len(near)+1]
    return near[int(rng.integers(len(near)))]
# inst: sustained set, short set, gain dB, pan, wet
P={'v1':('vln','vln_s',1.0,-.55,.9),'v2':('vln','vln_s',-.5,.5,.9),'va':('vla','vla_s',-3.0,.2,.9),'vc':('vc','vc_s',-1.0,.08,.85),'cb':('cb','cb_s',-5.0,.12,.8),
   'fl1':('flnv',None,-1.5,-.2,1.1),'fl2':('flnv',None,-3.0,-.1,1.1),'ob1':('ob',None,-2.5,.1,1.1),'ob2':('ob',None,-4.5,.18,1.1),'bn':('bn',None,-4,.25,1.0),
   'hn1':('hn',None,-3.5,-.38,1.4),'hn2':('hn',None,-4.5,-.32,1.4),'tp1':('tp',None,-1,.38,1.3),'tp2':('tp',None,-2,.44,1.3),'timp':('timp',None,-10,.3,1.3)}
N=int(END*SR); dry=np.zeros((N,2),np.float32); wet=np.zeros((N,2),np.float32); STEM={}
bars=list(range(B0,B1+1,4))
def lvl(m):
    row=[]
    for b in bars:
        x=m[int((sec((b-1)*3)-t00)*SR):int((sec(min(b+3,B1)*3)-t00)*SR)]; r=np.sqrt((x**2).mean()) if len(x) else 0; row.append(round(float(20*np.log10(r)),1) if r>1e-6 else None)
    return row
def db(x): return 10**(x/20)
for inst,(sus,sh,gain,pan,w) in P.items():
    buf=np.zeros((N,2),np.float32); L=[]
    for n in TL[inst]:
        t,d=F(n['t']),F(n['d']); 
        if L and L[-1]['tie'] and L[-1]['p']==n['p'] and L[-1]['t']+L[-1]['d']==t: L[-1]['d']+=d; L[-1]['tie']=n['tie']; L[-1]['lev2']=n['lev2']; continue
        n=dict(n); n['t'],n['d']=t,d; L.append(n)
    slur=False; prev=None
    for j,n in enumerate(L):
        bar=int(n['t']/F(3,4))+1; pos=n['t']%F(3,4)
        inslur=slur
        if n['ss']: slur=True
        if n['se']: slur=False
        legato_out=slur
        if not B0<=bar<=B1: continue
        q0=float(n['t']*4); q1=float((n['t']+n['d'])*4); s0=sec(q0)-t00; dur=sec(q1,True)-t00-s0; A0,A1=arc(q0),arc(q1)
        if bar==257: dur+=1.9
        art=n['art']; stac='-.' in art; ten='--' in art
        ln=dur*(.5 if stac else .9 if ten else 1.03 if legato_out else .93 if dur>.5 else .97)
        if inst in('tp1','tp2','hn1','hn2') and dur<.3: ln=dur*.7
        reps=[(0,ln,n['p'])]
        if 'trill' in art: up=[p+2 for p in n['p']]; k=ln/4; reps=[(i*k,k*1.05,up if i%2==0 else n['p']) for i in range(4)]
        acc=(.8 if pos==0 else .45 if pos==F(1,4) and n['d']>=F(1,4) else 0)+(-.7 if (n['t']%F(1,8))!=0 and n['d']<=F(1,16) else 0)+rng.normal(0,.35)
        j0=float(rng.normal(0,.005))
        for dt,l,ps in reps:
            for ci,m in enumerate(ps):
                lev=n['lev']; g=db(gain+A0+(lev-.6)*24+acc-(2.0 if len(ps)>1 else 0)); g2=db(gain+A1+(n['lev2']-.6)*24+acc-(2.0 if len(ps)>1 else 0))
                st=int(max(0,(s0+dt+j0))*SR); 
                if inst=='timp':
                    a=min([a for a in I['timp'] if a['v']==(1 if lev<.4 else 3 if lev<.8 else 4)] or I['timp'],key=lambda a:abs(a['tp']-m)+rng.random()*.2)
                    need=int((l+1.6)*SR); y,_=shifted(a,m,need); y=y[:need].copy(); rel=int(1.2*SR); k0=min(len(y),need); e=np.ones(k0,np.float32); r=min(rel,k0); e[-r:]=np.linspace(1,0,r)**2; y=y[:k0]*e[:,None]*g*1.6
                    e1=min(N,st+len(y)); buf[st:e1]+=y[:e1-st]; continue
                a=pick(sus,m,lev,1 if inst in('v2','fl2','ob2','hn2','tp2') else 0)
                string=sh is not None; short=l<.42
                calm=129<=bar<=148; rel=(.14 if short else .30) if calm else (.09 if short else .16); 
                if legato_out: rel=(.12 if short else .2) if calm else (.07 if short else .11)
                need=int((l+rel)*SR); y,att=shifted(a,m,need+int(1.2*SR))
                # bowed samples speak slowly: enter the sample part-way into its attack
                skip=int(att*(.92 if (short or inslur) else .55)) if string else int(att*(.5 if short else .15))
                if short and string: skip+=int(rng.integers(0,int(.35*SR)))
                skip=min(skip,max(0,len(y)-need-1)); z=y[skip:skip+need]
                fi=int(SR*(.018 if short else .03 if inslur and not calm else .09 if calm and string else .055 if string else .022)); k0=len(z)
                if k0<100: continue
                e=np.linspace(g,g2,k0,dtype=np.float32); fi=min(fi,k0//2); e[:fi]*=np.sin(np.linspace(0,np.pi/2,fi))
                r=min(int(rel*SR),k0-fi); e[-r:]*=np.cos(np.linspace(0,np.pi/2,r))
                if l>.9 and not ten: e*=1+.12*np.sin(np.pi*np.linspace(0,1,k0))
                z=z*e[:,None]
                if string and inst!='cb' and MUTE[0]<=bar<=MUTE[1]: z=.35*z+1.0*sosfilt(LP,z,axis=0)      # con sordino
                e1=min(N,st+k0); buf[st:e1]+=z[:e1-st]
                if string and not inslur and not (MUTE[0]<=bar<=MUTE[1]) and (short or stac or ten or lev>.7):      # bow attack
                    b=pick(sh,m,lev,1 if inst=='v2' else 0); nn=int(min(.45,l+.12)*SR); y2,_=shifted(b,m,nn); y2=y2[:nn]; q=len(y2); e2=np.ones(q,np.float32); r=min(q,int(.12*SR)); e2[-r:]=np.linspace(1,0,r); c=.85 if stac else .55 if short else .3
                    e1=min(N,st+q); buf[st:e1]+=(y2*e2[:,None]*g*c)[:e1-st]
    if inst in('v1','v2'): buf=sosfilt(butter(1,9000,'low',fs=SR,output='sos'),buf,axis=0).astype(np.float32)
    mono=buf.mean(1); th=(pan+1)*np.pi/4; lr=np.stack([np.cos(th),np.sin(th)]).astype(np.float32)*1.2
    out=.6*mono[:,None]*lr+.4*buf*lr; dry+=out; wet+=out*w; STEM[inst]=lvl(mono); CACHE.clear(); RAW.clear(); del buf,mono,out
# ---- room
rt=1.9; nr=int(2.4*SR); tt=np.arange(nr)/SR; ir=np.zeros((nr,2),np.float32)
for c in (0,1):
    nz=rng.standard_normal(nr); lo=sosfilt(butter(2,2200,'low',fs=SR,output='sos'),nz)*10**(-3*tt/rt); hi=sosfilt(butter(2,[2200,7500],'band',fs=SR,output='sos'),nz)*10**(-3*tt/(rt*.55)); h=(lo*1.0+hi*.6)*np.minimum(1,tt/.03)
    h=np.concatenate([np.zeros(int(.016*SR)),h])[:nr]
    for dly,gg in ((.011+.003*c,.5),(.019-.002*c,.4),(.029+.004*c,.3),(.041,.24)): h[int(dly*SR)]+=gg*6
    ir[:,c]=h/np.sqrt((h**2).sum())
rev=np.stack([oaconvolve(wet[:,c],ir[:,c])[:N] for c in (0,1)],1); del wet; rev=sosfilt(butter(1,120,'high',fs=SR,output='sos'),rev,axis=0).astype(np.float32)
mix=dry+.42*rev; del dry,rev; mix=sosfilt(butter(2,32,'high',fs=SR,output='sos'),mix,axis=0)
pk=np.abs(mix).max(); mix=np.tanh(mix/pk*1.25)/np.tanh(1.25)*.89
fo=int(2.5*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]
sf.write(OUTF,mix.astype(np.float32),SR,subtype='PCM_16')
# ---- report: level of each part per variation (dB), so balance can be read without ears
rep=STEM
tot=[]
for b in bars:
    x=mix[int((sec((b-1)*3)-t00)*SR):int((sec(min(b+3,B1)*3)-t00)*SR)]; tot.append(round(20*np.log10(np.sqrt((x**2).mean())),1))
json.dump(dict(bars=bars,parts=rep,mix=tot,starts={b:round(sec((b-1)*3)-t00,2) for b in range(B0,B1+1)}),open(OUTF.replace('.wav','_levels.json'),'w'))
print('length %.1f min'%(END/60))
