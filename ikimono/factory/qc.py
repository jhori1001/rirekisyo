"""機械で測れる項目は必ず実測。1つでも不合格なら点数に関係なく完成にしない。"""
import re, json, subprocess
from collections import Counter
from . import library, meta
from .common import *
def probe(p):
    j=json.loads(sh("ffprobe","-v","error","-show_streams","-show_format","-of","json",p).stdout); v=next(s for s in j["streams"] if s["codec_type"]=="video"); a=next(s for s in j["streams"] if s["codec_type"]=="audio")
    return dict(dur=float(j["format"]["duration"]),w=v["width"],h=v["height"],fps=v["r_frame_rate"],vd=float(v["duration"]),ad=float(a["duration"]),size=int(j["format"]["size"]))
def analyse(p):
    e=sh("ffmpeg","-hide_banner","-i",p,"-vf","scale=480:-2,blackdetect=d=0.3:pix_th=0.08,freezedetect=n=0.0008:d=2.5","-af","ebur128=peak=true","-f","null","-").stderr
    return dict(lufs=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1]),peak=float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",e)[-1]),black=re.findall(r"black_start:([\d.]+)",e),freeze=re.findall(r"freeze_start: ([\d.]+)",e))
def run(pid):
    o=out(pid); C=[]; sc=load(proj(pid)/"script.json"); refs=load(proj(pid)/"references.json"); scenes=load(o/"scenes.json"); mt=load(proj(pid)/"meta.json"); spec=load(proj(pid)/"shots.json")
    def ck(n,okv,d=""): C.append(dict(check=n,ok=bool(okv),detail=str(d)))
    for f,k,w,h,lo,hi in(("main.mp4","main",1920,1080,60,240),("shorts.mp4","shorts",1080,1920,15,40)):
        p=probe(o/f); a=analyse(o/f); ck(f"{k}: 解像度とfps",(p["w"],p["h"],p["fps"])==(w,h,"30/1"),p); ck(f"{k}: 尺 {lo}〜{hi}秒",lo<=p["dur"]<=hi,round(p["dur"],2)); ck(f"{k}: 映像と音声の長さが一致",abs(p["vd"]-p["ad"])<.1,(p["vd"],p["ad"]))
        ck(f"{k}: 音量 -14±1 LUFS",abs(a["lufs"]+14)<=1,a["lufs"]); ck(f"{k}: ピーク -0.8dB以下",a["peak"]<=-.8,a["peak"]); ck(f"{k}: 黒画面なし",not a["black"],a["black"]); ck(f"{k}: 2.5秒以上の静止なし",not a["freeze"],a["freeze"])
        sr=(o/("subtitles.srt" if k=="main" else "subtitles_shorts.srt")).read_text(); norm=lambda s:re.sub(r"[\s、。*!/|]","",s); body=[b.split("\n")[2:] for b in sr.strip().split("\n\n")]
        ck(f"{k}: 字幕に欠落なし",norm("".join(sum(body,[])))==norm(cens("".join(l["text"] for l in sc[k])))); ck(f"{k}: 字幕2行以内",all(len([x for x in b if x])<=2 for b in body))
        ts=re.findall(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)",sr); du=[(int(t[4])*3600+int(t[5])*60+int(t[6])+int(t[7])/1e3)-(int(t[0])*3600+int(t[1])*60+int(t[2])+int(t[3])/1e3) for t in ts]; cps=[len("".join(b))/d for b,d in zip(body,du)]
        ck(f"{k}: 字幕表示0.55秒以上・毎秒13字以下",min(du)>=.55 and max(cps)<=13,f"最短{min(du):.2f}s 最大{max(cps):.1f}字/s")
        ck(f"{k}: 出典IDがすべて実在",all(r in refs for l in sc[k] for r in l["refs"])); L=[x["end"]-x["start"] for s in scenes[k]["scenes"] for x in s["shots"]]; ck(f"{k}: カット平均1.5〜5秒",1.5<=sum(L)/len(L)<=5,f"平均{sum(L)/len(L):.1f}s 最長{max(L):.1f}s / {len(L)}カット")
        cnt=Counter(x["asset"] for v in spec[k].values() for x in v if "asset" in x); ck(f"{k}: 同じ素材は3回まで",not cnt or max(cnt.values())<=3,cnt.most_common(3))
    if pid[:3]>="013":  # 文字だけの図解は禁止(2026-12-30 チャンネル主の指定)。それより前の作品は対象外
        cd=[x["name"] for k in spec for v in spec[k].values() for x in v if x.get("kind")=="gfx" and x.get("name") in("num","flow","pie","hbar","vs")]; ck("文字だけの図解なし(動物が動く専用アニメ)",not cd,cd)
    if pid[:3]>="048":  # ショートの最後は本編への誘導(2027-01-02 チャンネル主の指定)
        e=sc["shorts"][-1]; cu=scenes["shorts"]["scenes"][-1]["start"]; ck("ショートの最後に本編への誘導",e["purpose"]=="誘導" and "こちら" in e["text"] and any(x["type"]=="card" for s in spec["shorts"][e["id"]] for x in s.get("overlay",[])),e["text"])
        q=probe(o/"shorts_sns.mp4"); ck("Instagram・TikTok用は誘導の前で終わる",cu-.3<=q["dur"]<=cu+.05 and abs(q["vd"]-q["ad"])<.1,(cu,q["dur"]))
    tx=json.dumps([sc,spec,mt],ensure_ascii=False); ng=[w for w in CFG.get("ng_words",[]) if w in tx]; ck("使わない言葉が入っていない",not ng,ng)
    if mt.get("strict_words",True):
        for k in("main","shorts"):
            tt=re.sub(r"[*!/|]","","".join(l["text"] for l in sc[k])); rp={w:tt.count(w) for w in CFG.get("insults_once",[]) if tt.count(w)>1}; rp.update({"くせに":tt.count("くせに")} if tt.count("くせに")>2 else {}); ck(f"{k}: 悪口の使い回しなし",not rp,rp)
    kn=[s["id"] for k in("main","shorts") for s in scenes[k]["scenes"] if any(w in re.sub(r"['/_、]","",s["kana"]) for w in CFG.get("ng_kana",[]))]; ck("既知の誤読なし",not kn,kn)
    A=[library.get(a) for a in meta.used(pid)]; ck("素材の許諾(商用可・改変可・出典あり)",all(library.ok(a["license"]) and a["source_url"] and a["author"] for a in A),f"{len(A)}点")
    from fontTools.ttLib import TTFont
    cm=TTFont(str(FONTS/"IkimonoGothic-Black.ttf")).getBestCmap(); tofu=[c for c in {library.short_credit(x) for x in A} if c and any(ord(ch) not in cm for ch in c)]; ck("作者名が文字化けしない",not tofu,tofu)
    de=(o/"description.txt").read_text(); ck("概要欄に音声・BGM・写真のクレジット",CFG["voice"]["credit"] in de and (not library.bgm_info(pid) or library.bgm_info(pid)["title"] in de) and (not any(library.short_credit(x) for x in A) or "作者名は画面右上に表示" in de))
    ck("YouTubeタイトル100字・概要欄5000バイト以内",len(mt["title"])<=100 and len(de.encode())<=5000 and "<" not in de and ">" not in de,len(de.encode())); ds=(o/"description_shorts.txt").read_text()
    ck("ショートの概要欄にもクレジット",ds.split("\n\n")[-2:]==de.split("\n\n")[-2:] and len(ds.encode())<=5000,len(ds.encode()))
    vis={x["asset"] for k in("main","shorts") for v in spec[k].values() for x in v if "asset" in x}; tn=[t["asset"] for t in mt["thumbnails"]+([mt["cover"]] if mt.get("cover") else []) if t["asset"] not in vis and library.short_credit(library.get(t["asset"]))]; ck("サムネの写真は動画内でも作者名を表示",not tn,tn)
    ck("必須ファイル",all((o/f).exists() for f in "main.mp4 shorts.mp4 cover_shorts.png caption_sns.txt thumbnail_01.png thumbnail_02.png thumbnail_03.png title.txt description.txt hashtags.txt script.txt narration.wav subtitles.srt scenes.json references.json asset_licenses.json".split()))
    vt={f:(o/f).read_text() for f in("subtitles.srt","subtitles_shorts.srt","title.txt","description.txt","description_shorts.txt","caption_sns.txt")}; nc=[f for f,t in vt.items() if cens(t)!=t]; ck("「死」は全部伏せ字(◯)",not nc,nc)
    rv=load(proj(pid)/"review.json"); sco=rv["scores"]; ck("AI審査の修正必須項目がゼロ",not rv.get("fatal"),rv.get("fatal")); tot=sum(sco.values()); hard=all(c["ok"] for c in C)
    verdict="機械検査に不合格。修正必須" if not hard else "人の確認待ち" if tot>=90 else f"人の判断待ち(AI評価{tot}点は基準の90点未満。80点台は改善、79点以下は再制作が目安)"
    save(o/"quality_report.json",dict(verdict=verdict,hard_checks_passed=hard,ai_self_score=tot,ai_self_score_note="AIの自己採点。完成の根拠にはしない。最終判断は人の視聴による",scores=sco,reviews=rv["reviews"],checks=C,human_approval=None,sfx_placeholder=sorted({x[0] for ls in sc.values() for l in ls for x in l.get("sfx") or [] if CFG.get("sfx",{}).get(x[0],{}).get("fallback") and not (ROOT/"library/sfx"/CFG["sfx"][x[0]]["file"]).exists()}),pending=[f'効果音「{v["title"]}」の入手元と利用条件が未記入(config.json の sfx)' for k,v in CFG.get("sfx",{}).items() if not(v.get("source_url") and v.get("license")) and any(x[0]==k for ls in sc.values() for l in ls for x in l.get("sfx") or [])]))
    bad=[f'{c["check"]} ({c["detail"]})' for c in C if not c["ok"]]
    if bad: raise RuntimeError("品質検査に不合格: "+" / ".join(bad))
