import json,subprocess,cv2,numpy as np
import sys; P=sys.argv[1]
from concurrent.futures import ThreadPoolExecutor
S="work/look"; __import__("os").makedirs(S,exist_ok=True); o="output/"+P+"/"
q=json.load(open(o+"quality_report.json")); print(sum(c["ok"] for c in q["checks"]),len(q["checks"]),q["pending"],q.get("sfx_placeholder"),[(c["check"],c["detail"]) for c in q["checks"] if not c["ok"] or any(w in c["check"] for w in("音量","尺","5000"))])
sc=json.load(open(o+"scenes.json"))
for k,w,h,c in(("main",480,270,6),("shorts",225,400,8)):
    raw=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-t","4","-i",o+k+".mp4","-ac","1","-ar","8000","-f","f32le","-"],capture_output=True).stdout,np.float32); print(k,"dB/0.1s",[int(20*np.log10(np.sqrt(np.mean(raw[i:i+800]**2))+1e-6)) for i in range(0,len(raw)-800,800)])
    T=[(s["start"]+s["end"])/2 if isinstance(s,dict) and k=="x" else s["end"]-.12 for x in sc[k]["scenes"] for s in x["shots"]]
    def fr(a):
        i,t=a; f=f"{S}/fr_{P}_{k}_{i}.png"; subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(t),"-i",o+k+".mp4","-frames:v","1","-vf",f"scale={w}:{h}",f]); return cv2.imread(f)
    with ThreadPoolExecutor(4) as e: I=list(e.map(fr,enumerate(T)))
    I=[np.zeros((h,w,3),np.uint8) if x is None else x for x in I]
    while len(I)%c: I.append(np.zeros((h,w,3),np.uint8))
    cv2.imwrite(f"{S}/{P}_{k}.jpg",np.vstack([np.hstack(I[j:j+c]) for j in range(0,len(I),c)]))
cv2.imwrite(f"{S}/{P}_th.jpg",np.hstack([cv2.resize(cv2.imread(f"{o}thumbnail_0{i}.png"),(640,360)) for i in(1,2,3)]))
