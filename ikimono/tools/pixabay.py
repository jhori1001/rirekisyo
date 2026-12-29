"""Pixabay の動く実写映像を探す・取る。APIキーは環境変数 PIXABAY_KEY か ~/.ikv_pixabay_key(リポジトリには絶対に置かない)。
  python tools/pixabay.py search <略号> "検索語" ["検索語2" ...]     サムネ一覧 work/<略号>/v_list.jpg(AI生成と低画質は除外)
  python tools/pixabay.py fetch  <略号> ID ID ...                   1080p以下で取り、中身のコマ一覧 v_strip.jpg を作る
  python tools/pixabay.py add    <略号> "学名" ID ID ...            素材として登録(ID は gv_番号、kind=video)
決まり: 検索結果は24時間使い回す、大量一括取得はしない、毎分100回まで。使う分だけ取る。"""
import sys,os,json,pathlib,shutil,time,subprocess,urllib.request,urllib.parse; sys.path.insert(0,'.')
import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from factory import library as L
def key():
    k=os.environ.get("PIXABAY_KEY") or (pathlib.Path.home()/".ikv_pixabay_key").read_text(); return k.strip()
def rd(u): return urllib.request.urlopen(urllib.request.Request(u,headers=L.UA),timeout=60).read()
def file(h): v=h["videos"]; return v["large"] if 0<v["large"]["height"]<=1080 else v["medium"]
def main():
    cmd,n,*a=sys.argv[1:]; D=pathlib.Path("work")/n; D.mkdir(parents=True,exist_ok=True); J=D/"v.json"; A=json.loads(J.read_text()) if J.exists() else {"q":{},"hit":{}}
    if cmd=="search":
        for q in a:
            if time.time()-A["q"].get(q,0)<86400: continue
            try: r=json.loads(rd("https://pixabay.com/api/videos/?"+urllib.parse.urlencode(dict(key=key(),q=q,per_page=60,safesearch="true"))))
            except urllib.error.HTTPError as e: sys.exit(f"検索失敗 {e.code}")  # URLにキーが入るので表示しない
            print(q,r["totalHits"]); A["q"][q]=time.time(); time.sleep(.7)
            for h in r["hits"]:
                if not(h.get("isAiGenerated") or h.get("isLowQuality") or h["type"]=="animation"): A["hit"][str(h["id"])]=h
        J.write_text(json.dumps(A)); H=list(A["hit"].values())[:96]
        def th(h):
            o=np.zeros((152,240,3),np.uint8)
            try: im=cv2.resize(cv2.imdecode(np.frombuffer(rd(h["videos"]["tiny"]["thumbnail"]),np.uint8),1),(236,133)); o[16:149,:236]=im
            except Exception: pass
            cv2.putText(o,f'{h["id"]} {h["duration"]}s {h["tags"][:14]}',(2,12),0,.4,(255,255,255),1); return o
        with ThreadPoolExecutor(4) as e: I=list(e.map(th,H))
        if not I: return print("0件")
        while len(I)%8: I.append(np.zeros((152,240,3),np.uint8))
        cv2.imwrite(str(D/"v_list.jpg"),np.vstack([np.hstack(I[j:j+8]) for j in range(0,len(I),8)])); print(D/"v_list.jpg",len(H)); return
    sci=a.pop(0) if cmd=="add" else None
    def g(i):
        p=D/f"v{i}.mp4"
        if not p.exists(): L.dl(file(A["hit"][i])["url"],p)
        return p
    with ThreadPoolExecutor(3) as e: F=list(e.map(g,a))
    if cmd=="fetch":
        R=[]
        for i,p in zip(a,F):
            c=cv2.VideoCapture(str(p)); N=int(c.get(7)); s=np.zeros((146,1840,3),np.uint8)
            for k in range(8):
                c.set(1,int(N*(k+.5)/8)); ok,im=c.read()
                if ok: s[16:146,k*230:k*230+230]=cv2.resize(im,(230,130))
            cv2.putText(s,f'{i} {A["hit"][i]["duration"]}s {A["hit"][i]["user"]}',(3,12),0,.45,(255,255,255),1); R.append(s)
        cv2.imwrite(str(D/"v_strip.jpg"),np.vstack(R)); print(D/"v_strip.jpg")
    if cmd=="add":
        L.FILES.mkdir(parents=True,exist_ok=True)
        for i,p in zip(a,F):
            h=A["hit"][i]; t=L.FILES/f"gv_{i}.mp4"
            if not t.exists(): shutil.copy(p,t)
            L.add(f"gv_{i}",file(h)["url"],"video",h["user"],"Pixabay","https://pixabay.com/service/license-summary/",h["pageURL"],(h.get("name") or h["tags"])[:80],sci); print("登録",f"gv_{i}")
main()
