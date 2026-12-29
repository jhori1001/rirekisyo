"""iNaturalist の写真(CC0 / CC BY)を探す・取る。
  python tools/photos.py search <略号> "学名" ["学名2" ...]   一覧画像 work/<略号>/list_N.jpg と候補 c.json を作る
  python tools/photos.py fetch  <略号> 番号 番号 ...          原寸を取り、確認用の picked.jpg を作る
  python tools/photos.py add    <略号> 番号 番号 ...          素材として登録(ID は 略号_番号)"""
import sys,json,pathlib,shutil,urllib.request; sys.path.insert(0,'.')
import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from factory import library as L
def cell(im,t,w,h):
    o=np.zeros((h,w,3),np.uint8)
    if im is not None: q=min(w/im.shape[1],h/im.shape[0]); im=cv2.resize(im,None,fx=q,fy=q,interpolation=3); o[:im.shape[0],:im.shape[1]]=im[:h,:w]
    for c,k in(((0,0,0),4),((0,255,255),2)): cv2.putText(o,t,(4,22),0,.7,c,k)
    return o
def sheet(I,c,p):
    while len(I)%c: I.append(np.zeros_like(I[0]))
    cv2.imwrite(str(p),np.vstack([np.hstack(I[j:j+c]) for j in range(0,len(I),c)])); print(p)
def main():
    cmd,n,*a=sys.argv[1:]; D=pathlib.Path("work")/n; D.mkdir(parents=True,exist_ok=True); J=D/"c.json"
    if cmd=="search":
        R=[r for t in a for pg in(1,2) for r in L.inat(t,100,pg) if min(r.get("w") or 0,r.get("h") or 0)>=900]; J.write_text(json.dumps(R,ensure_ascii=False)); c={}; P=[]
        for i,r in enumerate(R):  # 1観察につき最大4枚
            c[r["page"]]=c.get(r["page"],0)+1
            if c[r["page"]]<=4: P.append((i,r))
        def th(x):
            try: im=cv2.imdecode(np.frombuffer(urllib.request.urlopen(urllib.request.Request(x[1]["thumb"],headers=L.UA),timeout=20).read(),np.uint8),1)
            except Exception: im=None
            return cell(im,str(x[0]),266,200)
        with ThreadPoolExecutor(6) as e: I=list(e.map(th,P[:126]))
        print(len(R),"枚"); [sheet(I[s:s+63],9,D/f"list_{s//63}.jpg") for s in range(0,len(I),63)]; return
    R=json.loads(J.read_text()); a=[int(x) for x in a]
    def g(i):
        p=D/f"{i}.jpg"
        if not p.exists(): L.dl(R[i]["url"],p)
        return p
    with ThreadPoolExecutor(4) as e: F=list(e.map(g,a))
    if cmd=="fetch": sheet([cell(cv2.imread(str(p)),str(i),400,300) for i,p in zip(a,F)],6,D/"picked.jpg")
    if cmd=="add":
        L.FILES.mkdir(parents=True,exist_ok=True)
        for i,p in zip(a,F):
            r=R[i]; t=L.FILES/f'{n}_{i}{pathlib.Path(r["url"].split("?")[0]).suffix.lower()}'
            if not t.exists(): shutil.copy(p,t)
            L.add(f"{n}_{i}",r["url"],"photo",r["author"],r["license"],r["license_url"],r["page"],r["title"],r["title"].split(" obs")[0]); print("登録",f"{n}_{i}")
main()
