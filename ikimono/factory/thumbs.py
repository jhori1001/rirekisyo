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
def run(pid):
    for i,t in enumerate(cens(load(proj(pid)/"meta.json")["thumbnails"]),1): make(t,out(pid)/f"thumbnail_{i:02}.png")
    # 使うサムネは冒頭のタイトル画面(チャンネル主の指定)。02・03は予備
    title_frame(pid,"main",out(pid)/"thumbnail_01.png","1280:720"); title_frame(pid,"shorts",out(pid)/"cover_shorts.png","1080:1920")
