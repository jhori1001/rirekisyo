"""BGM・効果音をすべて数式から合成(外部音源なし=権利は制作者)。ナレーションに合わせてダッキング。"""
import numpy as np, wave, subprocess
from scipy.signal import butter, sosfilt
from .common import CFG, ROOT
SR=48000; rng=np.random.default_rng(7)
f=lambda m:440*2**((m-69)/12)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def flt(x,c,k): return sosfilt(butter(2,c,k,fs=SR,output="sos"),x)
def pizz(m,d=.35):
    n=int(SR*.7); t=np.arange(n)/SR; h=sum(np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*k*3.2)/k**1.25 for k in range(1,8)); return h*env(n,.002,d)*.5
def marimba(m):
    n=int(SR*.6); t=np.arange(n)/SR; return (np.sin(2*np.pi*f(m)*t)*np.exp(-t/.17)+.35*np.sin(2*np.pi*f(m)*3.93*t)*np.exp(-t/.035))*np.minimum(t/.002,1)*.6
def bassoon(m,l=.28):
    n=int(SR*l); t=np.arange(n)/SR; x=sum(a*np.sin(2*np.pi*f(m)*k*t) for k,a in enumerate((.6,1,.7,.35,.22,.1),1)); e=np.minimum(t/.015,1)*np.minimum((l-t)/.05,1); return flt(x*e*.3,1400,"low")
def noise(l,d,c,k): n=int(SR*l); return flt(rng.standard_normal(n),c,k)*env(n,.001,d)
def add(b,x,t,g=1.):
    i=int(t*SR); 
    if i>=len(b) or i<0: return
    x=x[:len(b)-i]; b[i:i+len(x)]+=x*g
def bgm(total,cues):
    """cues=[(time,section)] section: A(忍び足) B(軽快) tense(不穏) stop"""
    b=np.zeros(int(total*SR)+SR); beat=60/116
    sec=lambda t:[s for c,s in cues if c<=t+.02][-1:] or ["A"]
    BA=[36,43,39,43, 36,43,38,43, 32,39,36,39, 31,38,35,38]; CH=[(60,63),(60,63),(56,60),(55,59)]
    MA=[72,None,75,74,72,None,67,None, 72,74,75,None,79,None,78,None, 80,None,79,77,75,None,72,None, 71,None,74,None,67,68,71,None]
    BB=[39,46,43,46, 44,51,48,51, 41,48,44,48, 34,41,38,46]; CB=[(63,67),(60,63),(60,65),(58,62)]
    MB=[79,None,82,79,75,None,79,None, 80,79,77,None,75,72,None,None, 77,None,80,77,72,None,77,None, 74,75,77,None,70,None,None,None]
    n=int(total/beat)+1
    for i in range(n):
        t=i*beat; s=sec(t)[0]; k=i%16; bar=k//4
        if s=="stop": continue
        if s=="tense":
            if i%2==0: add(b,noise(.05,.008,3500,"high"),t,.12)
            if i%4==0: add(b,bassoon(24+(i//4)%2,beat*3.8),t,.9)
            if i%8==6: add(b,marimba(66),t,.35); add(b,marimba(72),t+beat/2,.35)
            continue
        ba,ch,me=(BA,CH,MA) if s=="A" else (BB,CB,MB)
        add(b,bassoon(ba[k]),t,.8); add(b,pizz(ba[k]+12),t,.5)
        for m in ch[bar]: add(b,pizz(m,.16),t+beat/2,.4)
        for h in (0,1):
            m=me[(k*2+h)%32]
            if m and (i//16)%3!=2: add(b,marimba(m),t+h*beat/2,.42)
        if s=="B": add(b,noise(.08,.02,6000,"high"),t+beat/2,.14)
        if i%2: add(b,noise(.06,.012,1800,"high"),t,.13)
    g=np.ones(len(b))
    for i,(t,s) in enumerate(cues):
        if s=="stop": g[int(t*SR):int(cues[i+1][0]*SR) if i+1<len(cues) else len(b)]=0
    w=int(.1*SR); b*=np.convolve(g,np.ones(w)/w,"same")
    return b[:int(total*SR)]
def bgm_file(path,total,cues,start=0):
    """配布元から入手したBGMをループ再生。tense=こもらせて小さく、stop=無音。"""
    raw=subprocess.run(["ffmpeg","-loglevel","error","-i",str(path),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    x=np.frombuffer(raw,np.float32).astype(float); n=round(total*SR); loud=np.flatnonzero(np.abs(x)>.01); x=x[int(start*SR):loud[-1]+1 if len(loud) else 0]  # 曲頭の指定と末尾の無音除去
    if len(x)<SR*5: raise ValueError("BGMが短すぎる(5秒未満)")
    k=SR//2; r=np.linspace(0,1,k); body=x[:-k].copy(); body[:k]=body[:k]*r+x[-k:]*(1-r)  # 継ぎ目をなめらかに
    y=np.concatenate([x[:k],np.tile(body,n//len(body)+2)[k:]])[:n]
    if cues and cues[0][1]=="stop" and len(cues)>1: q=int(cues[1][0]*SR); y=np.concatenate([np.zeros(q),y])[:n]  # 無音明けに曲頭を合わせる
    low=flt(y,500,"low"); g=np.ones(n); m=np.zeros(n)
    for i,(t,s) in enumerate(cues):
        a=int(t*SR); b=int(cues[i+1][0]*SR) if i+1<len(cues) else n
        if s=="stop": g[a:b]=0
        if s=="tense": m[a:b]=1
    w=np.ones(int(.1*SR))/int(.1*SR); g=np.convolve(g,w,"same"); m=np.convolve(m,w,"same"); return (y*(1-m)+low*m*.8)*g
def sfx(name):
    c=CFG.get("sfx",{}).get(name)
    if c and ((ROOT/"library/sfx"/c["file"]).exists() or not c.get("fallback")):  # 持ち込み効果音。最大音量をそろえて使う
        p=ROOT/"library/sfx"/c["file"]
        if not p.exists(): raise RuntimeError(f"効果音ファイルがない: {p}")
        x=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",str(p),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float); return x/np.abs(x).max()*c.get("gain",1)
    t=np.arange(int(SR*1.2))/SR
    if name=="don": return (np.sin(2*np.pi*(62*t+22*(1-np.exp(-t*22))/22*4))*np.exp(-t/.2)+np.pad(noise(.1,.02,900,"low"),(0,len(t)-int(SR*.1)))*.6)*.9
    if name=="stamp": return sfx("don")*1.1+np.pad(noise(.12,.018,1200,"high"),(0,len(t)-int(SR*.12)))*.5
    if name=="whoosh": n=int(SR*.55); x=rng.standard_normal(n); return flt(x,(500,2600),"band")*np.hanning(n)**2*.9
    if name=="ding": return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*2637*t)+.3*np.sin(2*np.pi*3951*t))*np.exp(-t/.3)*.28
    if name=="pop": n=int(SR*.09); u=np.arange(n)/SR; return np.sin(2*np.pi*(420*u+3800*u*u))*np.hanning(n)*.7
    if name=="pops":
        b=np.zeros(int(SR*1.3)); 
        for i in range(11): add(b,pizz(60+i*2,.06),i*.095,.5); add(b,sfx("pop"),i*.095,.35)
        return b
    if name=="chomp": return np.pad(noise(.07,.014,(700,3200),"band"),(0,int(SR*.05)))*1.3+np.pad(noise(.07,.014,(500,2200),"band"),(int(SR*.05),0))*1.5
    if name=="fanfare":
        b=np.zeros(int(SR*1.1))
        for i,(m,a,l) in enumerate([(67,0,.11),(67,.12,.11),(72,.24,.55),(76,.24,.55),(79,.24,.55)]): add(b,flt(bassoon(m,l)*1.4,300,"high"),a,.8)
        return b
    if name=="dull":  # 仮の間抜け音
        b=np.zeros(int(SR*.6)); add(b,bassoon(50,.16),0,1.3); add(b,bassoon(44,.34),.17,1.4); return b
    if name=="death": return sum(a*np.sin(2*np.pi*q*t)*np.exp(-t/d) for q,a,d in((2093,.5,.5),(4720,.2,.25),(2101,.3,.6)))*.35  # 仮の鈴
    raise KeyError(name)
def write(p,x):
    x=np.clip(x,-1,1)
    with wave.open(str(p),"wb") as w: w.setnchannels(1 if x.ndim==1 else x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes())
def mix(narr,cues,fx,d,track=None,start=0):
    total=len(narr)/SR; r=np.sqrt(np.mean(narr[np.abs(narr)>.01]**2)); narr=narr*(.12/r)
    b=bgm_file(track,total,cues,start) if track else bgm(total,cues); b*=.045/(np.sqrt(np.mean(b[np.abs(b)>1e-4]**2))+1e-9)
    k=int(.12*SR); lev=np.convolve(np.abs(narr),np.ones(k)/k,"same"); duck=1-.5*np.clip(lev/.05,0,1)
    s=np.zeros(len(narr)+2*SR)
    for t,n in fx: add(s,sfx(n),t,.34)
    write(d/"narration.wav",np.clip(narr*1.6,-.98,.98)); write(d/"work/mix_raw.wav",(narr+b*duck+s[:len(narr)])*.9)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",d/"work/mix_raw.wav","-af","pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000",d/"work/mix.wav"],check=True)
