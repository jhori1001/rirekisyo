"""投稿係(Muse など)に渡す post.json を作る。人が承認するまで ready は false。"""
import hashlib, time
from . import db
from .common import *
def build(pid):
    o=out(pid); q=load(o/"quality_report.json"); m=cens(load(proj(pid)/"meta.json")); de=(o/"description.txt").read_text(); base=f'{CFG["publish_base"]}/{o.name}'
    block=list(q.get("pending") or [])+([] if q["hard_checks_passed"] else ["機械検査に不合格の項目がある"])+([] if q.get("human_approval") else ["チャンネル主の承認がまだ"])
    f=lambda n:dict(url=f"{base}/{n}",bytes=(o/n).stat().st_size,sha256=hashlib.sha256((o/n).read_bytes()).hexdigest())
    sns=dict(type="vertical",video=f("shorts_sns.mp4" if (o/"shorts_sns.mp4").exists() else "shorts.mp4"),cover=f("cover_shorts.png"),caption_url=f"{base}/caption_sns.txt",caption=(o/"caption_sns.txt").read_text())
    c=dict(platform="youtube",tags=[h.lstrip("#") for h in m["hashtags"]],category_id="15",made_for_kids=False,language="ja",privacy="private")
    save(o/"post.json",dict(pid=pid,ready=not block,blockers=block,approved_at=q.get("human_approval"),rules="ready が true のときだけ投稿する。手順は ikimono/MUSE.md",videos=[
        dict(id=f"{pid}-main",type="regularVideo",title=m["title"],video=f("main.mp4"),thumbnail=f("thumbnail_01.png"),description_url=f"{base}/description.txt",description=de,**c),
        dict(id=f"{pid}-shorts",type="short",title=m.get("shorts_title",m["title"]+" #Shorts"),video=f("shorts.mp4"),description_url=f"{base}/description_shorts.txt",description=(o/"description_shorts.txt").read_text(),related_video_id=f"{pid}-main",**c),
        dict(id=f"{pid}-instagram",platform="instagram",**{**sns,"type":"reel"}), dict(id=f"{pid}-tiktok",platform="tiktok",**sns)]))
def approve(pid):
    o=out(pid)/"quality_report.json"; q=load(o); st={r["stage"]:r["state"] for r in db.q("SELECT stage,state FROM stages WHERE pid=?",pid)}
    from .pipeline import STAGES
    if not q["hard_checks_passed"] or any(st.get(s[0])!="done" for s in STAGES): raise RuntimeError("未完了の工程か、不合格の検査がある")
    if q.get("pending"): raise RuntimeError("承認前に解決が必要: "+" / ".join(q["pending"]))
    q["human_approval"]=time.strftime("%Y-%m-%d %H:%M"); q["verdict"]="完成(人が承認)"; save(o,q); db.status(pid,"完成"); build(pid)
