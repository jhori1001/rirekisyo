"""ショット単位でレンダリング(キャッシュ・再開可)→連結→字幕焼き込み→音声合成"""
import json, inspect, hashlib, subprocess, shutil, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from . import voice, audio, subs, library
from .common import *
D=str(FONTS/"DelaGothicOne-Regular.ttf"); G=str(FONTS/"IkimonoGothic-Black.ttf")
def timeline(pid,kind):
    sc=load(proj(pid)/"script.json")[kind]; vs=voice.synth(sc,out(pid)/"work/voice"); t=.12; L=[]
    for l,v in zip(sc,vs):
        d=len(v["audio"])/v["sr"]; L.append({**l,"start":round(t,3),"end":round(t+d,3),"chunk_starts":[round(s,3) for s in v["starts"]],"kana":v["kana"],"_a":v["audio"]}); t+=d+l["pause"]
    for a,b in zip(L,L[1:]+[{"start":t}]): a["next"]=round(b["start"],3)
    return L,t
def build_audio(pid,kind,L,total,synth=False):
    d=out(pid)/"work/alt_audio" if synth else out(pid) if kind=="main" else out(pid)/"work/shorts_audio"; (d/"work").mkdir(parents=True,exist_ok=True)
    n=np.zeros(int(total*audio.SR),np.float32); cues=[];fx=[]
    for l in L:
        i=int(l["start"]*audio.SR); a=l["_a"][:len(n)-i]; n[i:i+len(a)]+=a
        if l.get("bgm")=="none": cues.append((0,"stop"))  # 冒頭は無音。次のbgm指定で曲頭から始まる
        elif l.get("bgm"): cues.append((l["start"] if l["bgm"]!="stop" else l["end"]-.05,l["bgm"]))
        for name,fr in l.get("sfx",[]): fx.append((l["start"]+(l["end"]-l["start"])*fr,name))
    b=None if synth else library.bgm_info(pid); audio.mix(n,cues,fx,d,library.bgm(pid) if b else None,(b or {}).get("start",0)); return d/"work/mix.wav",cues,fx
def shots(pid,kind,L,total):
    spec=cens(load(proj(pid)/"shots.json")[kind]); S=[]
    for l in L:
        if l["id"] not in spec: raise ValueError(f"shots.json に {l['id']} がない")
        for s in spec[l["id"]]:
            at=s.get("at",0); t=l["start"]+(l["chunk_starts"][at] if isinstance(at,int) else at)
            S.append({**s,"line":l["id"],"t0":0 if not S else t})
    F=[round(s["t0"]*FPS) for s in S]+[round(total*FPS)]
    for s,a,b in zip(S,F,F[1:]):
        if b<=a: raise ValueError(f"ショット長が不正: {s}")
        s.update(f0=a,n=b-a,start=a/FPS,end=b/FPS)
    return S
SAFE=(108,972)  # 縦動画で文字を置く範囲。縦長のスマホのTikTokは左右を約9%ずつ切って表示する
def ov_img(o,W,H):
    """overlay: stamp(査定印) / tag(札) / big(大文字ツッコミ)"""
    k=o["type"]; tx=o.get("text","")
    if k=="card":  # 本編のサムネを貼る(ショート最後の誘導)
        im=Image.open(o["src"]).convert("RGB"); w=o["w"]; im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS); c=Image.new("RGBA",(im.width+24,im.height+24),"white"); c.paste(im,(12,12)); return np.array(c).astype(np.float32)
    if H>W and k!="tag":  # 安全範囲に入る大きさまで縮める
        z=o.get("size",{"stamp":150}.get(k,190)); F=D if k!="impact" else G; lim=SAFE[1]-SAFE[0]-z*(1.1 if k=="stamp" else .25)
        w=ImageFont.truetype(F,z).getlength(tx); o={**o,"size":int(z*min(1,lim/w))}
    if k=="impact":  # 特大テロップ: 縦グラデーション+白フチ+発光
        z=o.get("size",190); f=ImageFont.truetype(G,z); bb=f.getbbox(tx); p=int(z*.55); w,h=bb[2]-bb[0]+2*p,bb[3]-bb[1]+2*p; pos=(p-bb[0],p-bb[1])
        def mask(sw): m=Image.new("L",(w,h)); ImageDraw.Draw(m).text(pos,tx,font=f,fill=255,stroke_width=sw); return m
        c=[np.array([int(v[i:i+2],16) for i in(1,3,5)],float) for v in o.get("grad",["#FFE600","#FF8A00","#F01000"])]; y=np.clip((np.arange(h)-p)/(h-2*p),0,1)*(len(c)-1); i=np.minimum(y.astype(int),len(c)-2); g=np.array([c[a]*(1-(t-a))+c[a+1]*(t-a) for t,a in zip(y,i)]).astype(np.uint8)
        im=Image.new("RGBA",(w,h)); im.paste(Image.new("RGBA",(w,h),o.get("glow","#B4001E")),(0,0),mask(z//8).filter(ImageFilter.GaussianBlur(z//7)).point(lambda v:min(255,int(v*1.7))))
        im.alpha_composite(Image.composite(Image.new("RGBA",(w,h),"white"),Image.new("RGBA",(w,h)),mask(z//15))); im.paste(Image.fromarray(np.repeat(g[:,None],w,1)).convert("RGBA"),(0,0),mask(0)); return np.array(im).astype(np.float32)
    z=o.get("size",{"stamp":150,"tag":46,"big":190}[k]); f=ImageFont.truetype(G if k=="tag" else D,z); bb=f.getbbox(tx); w,h=bb[2]-bb[0],bb[3]-bb[1]
    p=int(z*.45); im=Image.new("RGBA",(w+p*2,h+p*2)); d=ImageDraw.Draw(im); pos=(p-bb[0],p-bb[1])
    if k=="stamp": d.rounded_rectangle((4,4,w+2*p-5,h+2*p-5),z//6,fill=(255,250,240,225),outline=CFG["colors"]["stamp"],width=max(6,z//11)); d.text(pos,tx,font=f,fill=CFG["colors"]["stamp"]); im=im.rotate(o.get("rot",9),expand=True,resample=Image.BICUBIC)
    elif k=="tag": d.rectangle((0,0,w+2*p,h+2*p),fill=(20,33,61,235)); d.rectangle((0,0,12,h+2*p),fill=CFG["colors"]["yellow"]); d.text(pos,tx,font=f,fill="white")
    else: d.text(pos,tx,font=f,fill=o.get("color","white"),stroke_width=z//9,stroke_fill="#100C0A"); im=im.rotate(o.get("rot",0),expand=True,resample=Image.BICUBIC)
    return np.array(im).astype(np.float32)
def paste(fr,im,cx,cy,k):
    if k!=1: im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR)
    h,w=im.shape[:2];x,y=int(cx-w/2),int(cy-h/2);X0,Y0=max(0,x),max(0,y);X1,Y1=min(fr.shape[1],x+w),min(fr.shape[0],y+h)
    if X1<=X0 or Y1<=Y0:return
    s=im[Y0-y:Y1-y,X0-x:X1-x]; a=s[...,3:]/255; r=fr[Y0:Y1,X0:X1]; r[:]=(r*(1-a)+s[...,2::-1]*a).astype(np.uint8)
def render_shot(a):
    s,W,H,dst,src,credit=a; n=s["n"]; tmp=str(dst)+".tmp.mp4"
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","14","-pix_fmt","yuv420p","-threads","1",tmp],stdin=subprocess.PIPE)
    cv2.setNumThreads(1); kind=s["kind"]; cap=None
    if kind=="photo":
        img=cv2.imread(str(src)); m=max(W/img.shape[1],H/img.shape[0])*1.6
        if m<1: img=cv2.resize(img,None,fx=m,fy=m,interpolation=cv2.INTER_AREA)
    else:
        cap=cv2.VideoCapture(str(src)); fps=cap.get(cv2.CAP_PROP_FPS) or 30; spd=s.get("speed",1); cap.set(cv2.CAP_PROP_POS_MSEC,s.get("ss",0)*1000); idx=-1; img=None
    z0,z1=s.get("zoom",[1,1.07] if kind=="photo" else [1,1]); fx,fy=s.get("focus",[.5,.5]); f2=s.get("focus2",[fx,fy]); punch=s.get("punch"); ovs=[(o,ov_img(o,W,H)) for o in s.get("overlay",[])]; cr=None
    if credit: cr=ov_img({"type":"tag","text":credit,"size":20},W,H); cr=cr[int(cr.shape[0]*.12):int(cr.shape[0]*.88)]; cr[...,3]*=.6
    for i in range(n):
        t=i/FPS
        if cap is not None:
            want=int(t*fps*spd+1e-6)
            while idx<want:
                ok,fr=cap.read()
                if not ok:
                    if img is None: raise RuntimeError(f"映像が読めない {src}")
                    break  # 末尾フレームで保持(QCの静止検出対象)
                img=fr; idx+=1
        p=i/max(1,n-1); z=z0+(z1-z0)*p; u,v=fx+(f2[0]-fx)*p,fy+(f2[1]-fy)*p
        if punch is not None and t>=punch: z*=1+(s.get("punch_z",1.35)-1)*min(1,(t-punch)/.1)
        h,w=img.shape[:2]; bob=s.get("bob",0); by=-abs(np.sin(t*np.pi*s.get("bob_hz",3)))*bob
        if bob: z*=1.06
        if s.get("fit")=="blur":
            bg=cv2.resize(cv2.GaussianBlur(cv2.resize(img,(W//24,H//24)),(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC); q=min(W/w,H/h)*z*s.get("fit_scale",1); M=np.float32([[q,0,W/2-w*q*u],[0,q,H*s.get("fit_y",.5)-h*q*v]]); fr=cv2.warpAffine(img,M,(W,H),dst=(bg*.6).astype(np.uint8),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_TRANSPARENT)
        else:
            q=max(W/w,H/h)*z; tx=min(0,max(W-w*q,W/2-w*q*u)); ty=min(0,max(H-h*q,H/2-h*q*v+by)); fr=cv2.warpAffine(img,np.float32([[q,0,tx],[0,q,ty]]),(W,H),flags=cv2.INTER_AREA if q<.6 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if s.get("shake") and t<.35: k=int(14*(1-t/.35)*(-1)**i); fr=np.roll(fr,k,0)
        if s.get("vignette"):
            if i==0: yy,xx=np.mgrid[0:H,0:W]; vg=np.clip(1.25-s["vignette"]*np.hypot((xx-W/2)/W,(yy-H*.42)/H*.8)*2,0,1)[...,None].astype(np.float32)
            fr=(fr*vg).astype(np.uint8)
        if s.get("dark"): fr=(fr*s["dark"]).astype(np.uint8)
        fr=np.ascontiguousarray(fr)
        if cr is not None: paste(fr,cr,(W if H<W else SAFE[1])-cr.shape[1]/2-14,(26 if H<W else 250),1)
        for o,im in ovs:
            a0=o.get("at",0)
            if t<a0 or t>o.get("until",1e9): continue
            e=min(1,(t-a0)/.13); X=W*o.get("x",.5)
            if H>W and o["type"]!="impact": hw=im.shape[1]/2; X=min(max(X,SAFE[0]+hw),SAFE[1]-hw) if hw*2<SAFE[1]-SAFE[0] else W/2
            paste(fr,im,X,H*o.get("y",.4),1+(1-e)*{"stamp":1.3,"impact":.9}.get(o["type"],-.45))
        ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    if ff.wait(): raise RuntimeError("encode失敗")
    os.replace(tmp,dst); return str(dst)
def render(pid,kind):
    W,H=(1920,1080) if kind=="main" else (1080,1920); o=out(pid); wk=o/"work"; seg=wk/"seg"; seg.mkdir(exist_ok=True)
    L,total=timeline(pid,kind); mixp,cues,fx=build_audio(pid,kind,L,total); S=shots(pid,kind,L,total); jobs=[];gj=[];paths=[]
    gsrc=hashlib.sha1((ROOT/"factory/graphics.html").read_bytes()+(ROOT/"factory/scenes.js").read_bytes()).hexdigest()
    hd=load(proj(pid)/"meta.json").get("gfx_head")  # 図解の見出し
    for s in S:
        for c in [x for x in s.get("overlay",[]) if x["type"]=="card"]:  # 誘導カードは本編のサムネと同じ絵
            f=wk/"card.png"  # 別プロセスで作る(ここで cv2 を使うと、後の並列書き出しが固まる)
            if not c.get("src"): sh(sys.executable,"-c","import sys;from factory import thumbs;from factory.common import *;thumbs.cover(cens(load(proj(sys.argv[1])/'meta.json'))['cover'],sys.argv[2])",pid,f)
            c.update(src=str(f),sha=hashlib.sha1(f.read_bytes()).hexdigest()[:10])
        spec={k:v for k,v in s.items() if k not in("f0","start","end","t0","line","at")}; cred=None
        if s["kind"]=="gfx":
            if hd: s["opt"]={**(s.get("opt") or {}),"head":hd}
            gd=(s["n"]+1)/FPS; h=hashlib.sha1(json.dumps([gsrc,s["name"],s.get("opt"),gd,W,H]).encode()).hexdigest()[:14]; src=seg/f"g_{h}.mp4"
            if not src.exists(): gj.append(dict(name=s["name"],dur=gd,W=W,H=H,opt=s.get("opt"),out=str(src)))
        else:
            A=library.get(s["asset"]); src=library.ensure(s["asset"]); cred=library.short_credit(A); spec["sha"]=A["sha1"]
        h=hashlib.sha1((json.dumps([spec,str(src.name),cred,W,H],sort_keys=True)+hashlib.sha1("".join(map(inspect.getsource,(render_shot,paste,ov_img))).encode()).hexdigest()).encode()).hexdigest()[:14]; dst=seg/f"s_{h}.mp4"; paths.append(dst)
        if not dst.exists() and dst not in [j[3] for j in jobs]: jobs.append((s,W,H,dst,src,cred))
    if gj: save(wk/"gjobs.json",gj); sh("node",ROOT/"factory/graphics.js",wk/"gjobs.json")
    with ProcessPoolExecutor(4) as ex: list(ex.map(render_shot,sorted(jobs,key=lambda j:-j[0]["n"])))
    name="main" if kind=="main" else "shorts"; assp=wk/f"{name}.ass"; subs.write([{**l,"text":cens(l["text"])} for l in L],W,H,assp,o/"subtitles.srt" if kind=="main" else o/"subtitles_shorts.srt")
    lst=wk/f"{name}.txt"; lst.write_text("".join(f"file '{p}'\n" for p in paths))
    sh("ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",lst,"-i",mixp,"-vf",f"ass={assp}:fontsdir={FONTS}","-c:v","libx264","-preset","medium","-crf","22","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-r",FPS,"-c:a","aac","-b:a","192k","-t",f"{total:.3f}","-movflags","+faststart",wk/f"{name}.part.mp4")
    os.replace(wk/f"{name}.part.mp4",o/f"{name}.mp4")
    if kind=="shorts" and L[-1]["purpose"]=="誘導":  # Instagram・TikTok用は、YouTubeへの誘導の前で終える
        e=L[-1]["start"]-.06; sh("ffmpeg","-y","-loglevel","error","-i",o/"shorts.mp4","-t",f"{e:.3f}","-af",f"afade=t=out:st={e-.3:.3f}:d=0.3","-c:v","libx264","-preset","medium","-crf","20","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",o/"shorts_sns.mp4")
    scenes=[]
    for l in L:
        ss=[s for s in S if s["line"]==l["id"]]
        scenes.append(dict(id=l["id"],start=l["start"],end=l["end"],narration=l.get("read") or voice.plain(l["text"]),subtitle=cens(voice.plain(l["text"])),kana=l["kana"],purpose=l["purpose"],references=l["refs"],bgm=l.get("bgm"),sfx=l.get("sfx",[]),shots=[{k:v for k,v in s.items() if k not in("t0","f0","n","line")}|{"source":library.get(s["asset"])["source_url"] if "asset" in s else "オリジナル図解(factory/graphics.html)"} for s in ss]))
    f=o/"scenes.json"; J=load(f) if f.exists() else {}; J[name]={"duration":round(total,2),"width":W,"height":H,"fps":FPS,"scenes":scenes}; save(f,J)
    return total
