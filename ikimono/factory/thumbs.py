"""サムネイル: 動物を大写し+極太文字3〜10字+査定印(チャンネル共通の意匠)"""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from . import library
from .common import *
D=str(FONTS/"DelaGothicOne-Regular.ttf"); W,H=1280,720
def make(t,dst):
    im=cv2.imread(str(library.ensure(t["asset"]))); h,w=im.shape[:2]; q=max(W/w,H/h)*t.get("zoom",1); u,v=t.get("focus",[.5,.5]); cx=t.get("place",[.5,.5])
    tx=min(0,max(W-w*q,W*cx[0]-w*q*u)); ty=min(0,max(H-h*q,H*cx[1]-h*q*v)); im=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA if q<1 else cv2.INTER_CUBIC)[int(-ty):int(-ty)+H,int(-tx):int(-tx)+W]
    f=im.astype(np.float32); f=(f-128)*1.12+134; g=f.mean(2,keepdims=True); f=g+(f-g)*1.25; yy,xx=np.mgrid[0:H,0:W]; f*=(1-.4*np.clip(np.hypot((xx-W*cx[0])/W,(yy-H*cx[1])/H)-.35,0,1))[...,None]
    im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)[...,::-1]).convert("RGBA"); d=ImageDraw.Draw(im)
    for x in t["text"]:
        z=x["size"]; fo=ImageFont.truetype(D,z); b=fo.getbbox(x["t"],stroke_width=z//7); la=Image.new("RGBA",(b[2]-b[0]+20,b[3]-b[1]+20)); e=ImageDraw.Draw(la); o=(10-b[0],10-b[1])
        e.text(o,x["t"],font=fo,fill="white",stroke_width=z//7,stroke_fill="white"); e.text(o,x["t"],font=fo,fill=x.get("color","#FFD91A"),stroke_width=z//11,stroke_fill="#100C0A")
        la=la.rotate(x.get("rot",0),expand=True,resample=Image.BICUBIC); im.alpha_composite(la,(max(0,int(x["x"]*W-la.width/2)),max(0,int(x["y"]*H-la.height/2))))
    if t.get("inset"):
        n=t["inset"]; q2=Image.open(library.ensure(n["asset"])).convert("RGB"); r=int(min(q2.size)*n["span"]); X,Y=int(q2.width*n["focus"][0]),int(q2.height*n["focus"][1]); z=n["d"]; q2=q2.crop((X-r//2,Y-r//2,X+r//2,Y+r//2)).resize((z,z),Image.LANCZOS); mk=Image.new("L",(z*2,z*2)); ImageDraw.Draw(mk).ellipse((0,0,z*2-1,z*2-1),fill=255); mk=mk.resize((z,z)); px,py=int(n["x"]*W-z/2),int(n["y"]*H-z/2); d.ellipse((px-12,py-12,px+z+12,py+z+12),fill="#D7261E"); im.paste(q2,(px,py),mk)
    if t.get("stamp"):
        z=66; fo=ImageFont.truetype(D,z); b=fo.getbbox(t["stamp"]["t"]); la=Image.new("RGBA",(b[2]-b[0]+60,b[3]-b[1]+52)); e=ImageDraw.Draw(la); e.rounded_rectangle((3,3,la.width-4,la.height-4),12,fill=(255,250,240,235),outline="#D7261E",width=9); e.text((30-b[0],26-b[1]),t["stamp"]["t"],font=fo,fill="#D7261E")
        la=la.rotate(9,expand=True,resample=Image.BICUBIC); im.alpha_composite(la,(int(t["stamp"]["x"]*W-la.width/2),int(t["stamp"]["y"]*H-la.height/2)))
    for i,c in enumerate(("#D7261E","#FFD91A")): d.rectangle((i*9,i*9,W-1-i*9,H-1-i*9),outline=c,width=9)
    im.convert("RGB").save(dst)
def title_frame(pid,kind,dst,size):
    """冒頭のタイトル画面(写真+赤黒のデカ文字)をそのまま切り出す"""
    s=load(out(pid)/"scenes.json")[kind]["scenes"][0]; sh("ffmpeg","-y","-loglevel","error","-ss",f'{(s["start"]+s["end"])/2:.2f}',"-i",out(pid)/f"{kind}.mp4","-frames:v","1","-vf",f"scale={size}:flags=lanczos",dst)
def cover_text(t,w,h):
    """2行の短いひと言。オレンジ→黄のグラデ+黒フチ+白フチ+青い光"""
    fo=ImageFont.truetype(str(FONTS/"IkimonoGothic-Black.ttf"),300); b=fo.getbbox(t); m=Image.new("L",(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(m).text((-b[0],-b[1]),t,font=fo,fill=255)
    q=min(w/m.width,h/m.height); m=m.resize((int(m.width*min(w/m.width,q*1.15)),int(m.height*min(h/m.height,q*1.25))),Image.LANCZOS); p=70
    c=Image.new("L",(m.width+2*p,m.height+2*p)); c.paste(m,(p,p)); a=np.array(c); L=Image.new("RGBA",c.size)
    dl=lambda r:cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))),(3,3),0)
    for col,k in(("#2F8CFF",cv2.GaussianBlur(dl(32),(0,0),9)),("#FFFFFF",dl(25)),("#0B0808",dl(12))): L.paste(Image.new("RGBA",c.size,col),(0,0),Image.fromarray(k))
    k=np.clip((np.arange(c.height)-p)/m.height,0,1)[:,None]; g=(np.array([240,80,30.])*(1-k)+np.array([255,226,58.])*k)[:,None].repeat(c.width,1)
    L.paste(Image.fromarray(g.astype(np.uint8)).convert("RGBA"),(0,0),c); return L
def cover(c,dst):
    """本編のサムネ(チャンネル主の指定)。meta.json の cover = asset 写真 / t [1行目,2行目] / h 写真の高さ(画面比) / f 写真の中の顔の位置 / p 画面での顔の位置 / br 明るさ。文字は左、動物は右"""
    f=cv2.imread(str(library.ensure(c["asset"])))[...,::-1].astype(np.float32); f=(f-118)*1.15+118+c.get("br",18); g=f.mean(2,keepdims=True); im=np.clip(g+(f-g)*1.3,0,255).astype(np.uint8); im=cv2.addWeighted(im,1.5,cv2.GaussianBlur(im,(0,0),3),-.5,0)
    q=c["h"]*H/im.shape[0]; im=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA if q<1 else cv2.INTER_CUBIC); ih,iw=im.shape[:2]
    x0=int(c["p"][0]*W-c["f"][0]*iw); y0=int(np.clip(c["p"][1]*H-c["f"][1]*ih,H-ih,0)); l=max(0,x0); r=max(0,W-x0-iw); im=im[-y0:-y0+H,max(0,-x0):max(0,-x0)+W-l-r]
    if l or r:  # 写真が足りない側は、端の色をぼかして伸ばす
        e=cv2.copyMakeBorder(im,0,0,l,r,cv2.BORDER_REPLICATE).astype(np.float32); bl=cv2.GaussianBlur(e,(0,0),60,sigmaY=260); w=np.ones(W,np.float32); n=170
        if l: w[:l]=0; w[l:l+n]=np.linspace(0,1,n)**1.5
        if r: w[W-r:]=0; w[W-r-n:W-r]=np.linspace(1,0,n)**1.5
        im=(e*w[None,:,None]+bl*(1-w[None,:,None])).clip(0,255).astype(np.uint8)
    im=Image.fromarray(im).convert("RGBA")
    for t,y in zip(c["t"],(.3,.7)):
        a=cover_text(t,620,250); k=Image.new("RGBA",im.size); k.paste(a,(int(.275*W-a.width/2),int(y*H-a.height/2))); im.alpha_composite(k)
    s=library.short_credit(library.get(c["asset"]))
    if s: fo=ImageFont.truetype(D,17); d=ImageDraw.Draw(im); w=d.textlength(s,font=fo); d.rectangle((W-w-14,0,W,26),fill="#000000"); d.text((W-w-7,1),s,font=fo,fill="white")
    im.convert("RGB").save(dst)
def run(pid):
    m=cens(load(proj(pid)/"meta.json"))
    for i,t in enumerate(m["thumbnails"],1): make(t,out(pid)/f"thumbnail_{i:02}.png")
    # 使うサムネは cover(038から)。ない動画は冒頭のタイトル画面。02・03は予備
    cover(m["cover"],out(pid)/"thumbnail_01.png") if m.get("cover") else title_frame(pid,"main",out(pid)/"thumbnail_01.png","1280:720")
    title_frame(pid,"shorts",out(pid)/"cover_shorts.png","1080:1920")
