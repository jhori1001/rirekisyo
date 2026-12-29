"""VOICEVOX: 文ごとに合成し、字幕チャンクの時刻をモーラ長から求める。"""
import io, json, re, wave, hashlib, urllib.request, urllib.parse, pathlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from .common import CFG
V = CFG["voice"]
def _post(path, q, body=None):
    r = urllib.request.Request(f'{V["url"]}{path}?{urllib.parse.urlencode(q)}', data=json.dumps(body).encode() if body is not None else b"", headers={"Content-Type":"application/json"})
    return urllib.request.urlopen(r, timeout=120).read()
def plain(t): return re.sub(r"[*!|/]", "", t)
def _moras(q, sp, pp):
    o=[]
    for a in q["accent_phrases"]:
        for m in a["moras"]: o.append((((m["consonant_length"] or 0)+m["vowel_length"])/sp, False))
        if a["pause_mora"]: o.append((a["pause_mora"]["vowel_length"]*pp/sp, True))
    return o
def _count(t):
    if not re.sub(r"[、。・\s]","",t): return 0
    q=json.loads(_post("/audio_query",{"text":t,"speaker":V["speaker"]})); return sum(len(a["moras"]) for a in q["accent_phrases"])
def line(l, cache):
    sp=l.get("speed") or V["speed"]; it=l.get("into") or V["intonation"]; text=l.get("read") or plain(l["text"])
    for a,b in CFG.get("reading",{}).items(): text=text.replace(a,b)  # 誤読する語の固定辞書
    key=hashlib.sha1(json.dumps([text,l["text"],sp,it,V],ensure_ascii=False).encode()).hexdigest()[:16]
    w,j=cache/f"{key}.wav",cache/f"{key}.json"
    if not (w.exists() and j.exists()):
        q=json.loads(_post("/audio_query",{"text":text,"speaker":V["speaker"]}))
        q.update(speedScale=sp,intonationScale=it,pitchScale=V["pitch"],prePhonemeLength=.02,postPhonemeLength=.05,pauseLengthScale=.72,outputSamplingRate=48000,outputStereo=False)
        w.write_bytes(_post("/synthesis",{"speaker":V["speaker"]},q))
        ms=_moras(q,sp,.72); n=sum(not p for _,p in ms)
        ch=[c for c in l["text"].split("/")]; cnt=[_count(plain(c)) for c in ch]; tot=sum(cnt); acc=0; starts=[]
        for c in cnt:
            tgt=acc*n/tot; t=.02/sp; k=0
            for d,p in ms:
                if k>=round(tgt) and not p: break
                t+=d; k+=not p
            starts.append(t if acc else 0.); acc+=c
        j.write_text(json.dumps({"kana":q["kana"],"starts":starts,"mora_total":n,"chunk_moras":cnt}))
    m=json.loads(j.read_text())
    with wave.open(str(w)) as f: a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768; sr=f.getframerate()
    return dict(audio=a,sr=sr,**m)
def synth(lines, cache):
    cache=pathlib.Path(cache); cache.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(4) as ex: return list(ex.map(lambda l: line(l,cache), lines))
