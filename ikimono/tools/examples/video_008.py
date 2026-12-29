import json,shutil,pathlib,sys; sys.path.insert(0,".")
from factory import library as L
from factory.common import save
S="work/"; A=json.load(open(S+"px.json")); f="projects/008_giraffe/shots.json"; d=json.load(open(f)); M,H=d["main"],d["shorts"]; used=set()
def V(i,ss,at=None,z=1,fo=(.5,.5),ov=None,**k):
    used.add(str(i)); return {**dict(kind="video",asset=f"gv_{i}",ss=ss,zoom=[z,z*1.04],focus=list(fo)),**({} if at is None else dict(at=float(at))),**({} if not ov else dict(overlay=ov)),**k}
def ov(k,n): return M[k][n].get("overlay") if k in M else H[k][n].get("overlay")
big={k:M["m07"][0][k] for k in("vignette","shake")}
M["m02"]=[V(134898,2,z=1.35,fo=(.5,.45)),V(267188,4,1,1.25,(.62,.5),ov("m02",1)),V(117992,0,2.2,1.15,(.55,.55))]
M["m03"]=[V(82399,3),M["m03"][1],V(198781,2,3)]
M["m04"][1]=V(94448,6,1.6,1.1,(.55,.5))
M["m05"]=[V(249458,0),V(267188,7,2,1.3,(.45,.5)),V(80121,3.6,3.6,1.1,(.4,.5))]
M["m06"]=[V(81466,4),V(85690,3,1.5),V(85689,14,3)]
M["m07"]=[V(227950,3,z=1.5,fo=(.45,.45),ov=ov("m07",0),**big)]
M["m08"][0]=V(85687,1)
M["m09"]=[V(191520,2),V(191520,14,1.6,1.25,(.4,.45),ov("m09",1))]
M["m12"]=[{**M["m12"][1],"at":0.0},V(167882,6,1.8)]
M["m13"]=[V(82400,8),V(82399,8,1.6,1.25,(.5,.45),ov("m13",1))]
M["m14"]=[V(218644,1,z=1.7,fo=(.55,.72)),V(117992,3,2),M["m14"][2]]
M["m15"]=[V(256964,20,z=1.6,fo=(.42,.68),ov=ov("m15",0),**big)]
M["m15b"]=[V(94447,1),V(94447,6,1.5,1.3,(.45,.4),ov("m15b",1))]
M["m16"]=[V(198781,15),V(94170,5,1.8,ov=ov("m16",1))]
M["m17"]=[M["m17"][0],{**M["m10"][0],"zoom":[1.6,1.75],"focus":[.6,.6],"at":1.7}]
M["m18"][0]=V(80121,8,z=1.2,fo=(.35,.5))
M["m19"][0]=V(134898,15,z=1.5,fo=(.5,.45))
M["m20"]=[V(227950,15,z=1.1),V(249458,3,1.7,1.25,(.5,.45))]
M["m21"]=[V(82399,11,z=1.32,fo=(.24,1.0),ov=ov("m21",0),**big)]
sb={k:H["s04"][0][k] for k in("vignette","shake")}
H["s02"]=[V(134898,4,z=1.2,fo=(.5,.5)),V(85690,5,1,fo=(.45,.5),ov=ov("s02",1)),V(227950,8,2.3,1.1,(.47,.5))]
H["s03"]=[V(81661,.3,fo=(.55,.5)),V(81028,5,1.8,fo=(.72,.5))]
H["s06"][1]=V(81028,14,1.4,1.25,(.6,.45),ov("s06",1))
H["s07"][1]=V(81028,17,1.5,fo=(.72,.5))
H["s08"]=[V(82400,12,fo=(.6,.5)),V(94447,9,1.6,fo=(.45,.5))]
H["s09"]=[V(82399,11,fo=(.3,.5),ov=ov("s09",0),**sb)]
L.FILES.mkdir(exist_ok=True)
for i in sorted(used):
    h=A[i]; v=h["videos"]; q=v["large"] if v["large"]["height"]<=1080 else v["medium"]; p=L.FILES/f"gv_{i}.mp4"
    if not p.exists(): shutil.copy(f"{S}px/{i}.mp4",p)
    L.add(f"gv_{i}",q["url"],"video",h["user"],"Pixabay","https://pixabay.com/service/license-summary/",h["pageURL"],(h.get("name") or h["tags"])[:80],"Panthera leo" if i in("80121","167882") else "Giraffa camelopardalis")
save(pathlib.Path(f),d)
n=sum(x["kind"]=="video" for x in sum(M.values(),[])); print("本編 映像",n,"/",sum(map(len,M.values())),"ショート 映像",sum(x["kind"]=="video" for x in sum(H.values(),[])),"/",sum(map(len,H.values())))
