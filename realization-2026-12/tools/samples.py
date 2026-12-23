"""Index the VSCO 2 CE samples: measured pitch, loudness and attack time of every file."""
import os,re,sys,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
R=sys.argv[1]
SETS={'vln':'Strings/Violin Section/susVib','vln_s':'Strings/Violin Section/Spic','vla':'Strings/Viola Section/susvib','vla_s':'Strings/Viola Section/spic','vc':'Strings/Cello Section/susvib','vc_s':'Strings/Cello Section/spic','cb':'Strings/Solo Contrabass/SusVib','cb_s':'Strings/Solo Contrabass/Spic','fl':'Woodwinds/Flute/susvib','flnv':'Woodwinds/Flute/susNV','ob':'Woodwinds/Oboe/Sus','obv':'Woodwinds/Oboe/Vib','bn':'Woodwinds/Bassoon/sus','hn':'Brass/F Horn/sus','tp':'Brass/Trumpet/sus','timp':'Percussion/Timpani'}
NM={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def f0(x,sr,guess):
    """harmonic-product style estimate near guess (midi, octave uncertain)"""
    n=min(len(x),sr); w=x[:n]*np.hanning(n); S=np.abs(np.fft.rfft(w,4*sr)); df=sr/(4*sr)
    best=None
    for o in (-12,0,12,24):
        for c in np.arange(-.6,.61,.02):
            f=440*2**((guess+o+c-69)/12); 
            if f<25 or f>2500: continue
            s=0
            for h in range(1,9):
                i=int(round(f*h/df)); 
                if i+2<len(S): s+=np.log(S[max(0,i-2):i+3].max()+1e-6)
            # penalise subharmonics: energy at half-integer multiples should be low
            for h in (.5,1.5,2.5):
                i=int(round(f*h/df)); s-=.5*np.log(S[max(0,i-2):i+3].max()+1e-6)
            if best is None or s>best[0]: best=(s,guess+o+c)
    return best[1]
out={}
for k,d in SETS.items():
    L=[]
    for fn in sorted(os.listdir(os.path.join(R,d))):
        if not fn.endswith('.wav'): continue
        x,sr=sf.read(os.path.join(R,d,fn),always_2d=True); m=x.mean(1)
        pk=np.abs(m).max(); 
        if pk<1e-4: continue
        env=np.sqrt(np.convolve(m**2,np.ones(441)/441,'same')); on=int(np.argmax(env>.08*env.max())); 
        att=int(np.argmax(env>.7*env[on:on+sr].max()))
        mm=re.search(r'_([A-G])(#?)(-?\d)_',fn)
        if mm: g=12*(int(mm[3])+1)+NM[mm[1]]+(1 if mm[2] else 0)
        elif k=='timp': g=45
        else: continue
        v=re.search(r'_v(\d)',fn); 
        seg=m[on+int(.15*sr):on+int(1.15*sr)]
        rms=float(np.sqrt((m[on:on+int(1.5*sr)]**2).mean()))
        L.append(dict(f=d+'/'+fn,g=g,p=round(float(f0(seg if len(seg)>4000 else m[on:],sr,g)),2),v=int(v[1]) if v else 1,sr=sr,on=on,att=att,len=len(m),rms=rms))
    out[k]=L; 
    from collections import Counter
    print(k,len(L),'octave offset',Counter(int(round((a['p']-a['g'])/12)) for a in L).most_common(3),'range',min(a['p'] for a in L),max(a['p'] for a in L),'vel',sorted({a['v'] for a in L}),'att ms',int(np.median([1000*(a['att']-a['on'])/a['sr'] for a in L])),'len s',round(np.median([a['len']/a['sr'] for a in L]),1),{a['sr'] for a in L})
json.dump(out,open(sys.argv[2] if len(sys.argv)>2 else 'samples.json','w'))
