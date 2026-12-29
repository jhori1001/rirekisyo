import time, json, traceback, argparse, sys, shutil
from . import db, library, render, thumbs, meta, qc, llm, voice, post
from .common import *
def need(*f):
    def g(pid):
        m=[x for x in f if not (proj(pid)/x).exists()]
        if m: raise RuntimeError("未作成: "+", ".join(m))
    return g
def st_plan(pid):
    p=load(proj(pid)/"plan.json"); dup=db.q("SELECT pid,title FROM projects WHERE subject=? AND pid!=?",p["subject"],pid)
    if dup and not p.get("allow_repeat"): raise RuntimeError(f"題材が過去動画と重複: {dup}")
def st_research(pid):
    if not (proj(pid)/"references.json").exists(): llm.research(pid)
def st_script(pid):
    if not ((proj(pid)/"script.json").exists() and (proj(pid)/"review.json").exists()): llm.write_and_review(pid)
def st_fact(pid):
    r=load(proj(pid)/"references.json"); s=load(proj(pid)/"script.json"); rv=load(proj(pid)/"review.json")
    bad=[l["id"] for k in s for l in s[k] for x in l["refs"] if x not in r]
    if bad: raise RuntimeError(f"出典のない行: {bad}")
    if rv.get("fatal"): raise RuntimeError(f"修正必須: {rv['fatal']}")
def st_voice(pid):
    for k,v in load(proj(pid)/"script.json").items(): voice.synth(v,out(pid)/"work/voice")
def st_assets(pid):
    d=proj(pid)
    if not (d/"shots.json").exists():
        if not (d/"candidates.json").exists():
            sci=load(d/"plan.json")["scientific"]; c=[]
            for i,x in enumerate(library.inat(sci,40)[:25]): c.append(dict(id=f"{pid[:3]}_p{i:02}",kind="photo",**x))
            for i,x in enumerate(library.commons(sci,"video",20)): c.append(dict(id=f"{pid[:3]}_v{i:02}",kind="video",**x))
            save(d/"candidates.json",c)
        raise RuntimeError("素材候補を candidates.json に用意した。動物の写り・種の同定を目視し、shots.json を作る(管理画面の「素材」で確認可)")
    for a in meta.used(pid): library.ensure(a)
def st_meta(pid): meta.run(pid)
def st_pack(pid): post.build(pid); db.log(pid,"pack","info","投稿待機。人の承認待ち")
# (工程, 関数, 画面上のステータス)
STAGES=[("plan",st_plan,"企画中"),("research",st_research,"調査中"),("script",st_script,"台本制作中"),("factcheck",st_fact,"ファクトチェック中"),("voice",st_voice,"音声生成中"),("assets",st_assets,"素材制作中"),("main",lambda p:render.render(p,"main"),"レンダリング中"),("shorts",lambda p:render.render(p,"shorts"),"レンダリング中"),("thumbnails",thumbs.run,"編集中"),("metadata",st_meta,"編集中"),("qc",qc.run,"確認待ち"),("package",st_pack,"確認待ち")]
def register(pid):
    p=load(proj(pid)/"plan.json"); t=time.time(); mt=proj(pid)/"meta.json"; p["title"]=load(mt).get("title",p["title"]) if mt.exists() else p["title"]; db.q("INSERT INTO projects VALUES(?,?,?,?,?,?) ON CONFLICT(pid) DO UPDATE SET title=excluded.title,subject=excluded.subject",pid,p["title"],p["subject"],"企画中",t,t)
def run(pid,frm=None):
    register(pid); names=[s[0] for s in STAGES]; done={r["stage"] for r in db.q("SELECT stage FROM stages WHERE pid=? AND state='done'",pid)}
    if frm:
        for n in names[names.index(frm):]: db.stage(pid,n,"todo"); done.discard(n)
    for n,f,lab in STAGES:
        if n in done: continue
        db.status(pid,lab); db.stage(pid,n,"running"); t=time.time(); print(f"[{pid}] {n} ...",flush=True)
        try: f(pid)
        except Exception as e:
            db.stage(pid,n,"error",time.time()-t,str(e)); db.status(pid,"エラー"); db.log(pid,n,"error",traceback.format_exc()[-3000:]); print(f"[{pid}] {n} 失敗: {e}\n直したら同じコマンドで、この工程から再開します"); return False
        db.stage(pid,n,"done",time.time()-t); print(f"[{pid}] {n} 完了 {time.time()-t:.1f}s",flush=True)
        for m in names[names.index(n)+1:]:  # 上流をやり直したら下流も無効
            if m in done and frm: done.discard(m)
    db.status(pid,"確認待ち"); return True
def new(subject,sci,title,hook):
    b=CFG.get("id_start",1); n=max([x for x in(int(p.name[:3]) for p in PROJECTS.iterdir() if p.name[:3].isdigit()) if b<=x<b+99]+[b-1])+1;  # PCごとに番号の範囲を分ける
    pid=f"{n:03}_{sci.split()[0].lower()}"; save(proj(pid)/"plan.json",dict(subject=subject,scientific=sci,title=title,hook=hook)); register(pid); return pid
def main():
    a=argparse.ArgumentParser(); s=a.add_subparsers(dest="c",required=True); r=s.add_parser("run"); r.add_argument("pid"); r.add_argument("--from",dest="frm"); n=s.add_parser("new"); [n.add_argument(x) for x in("subject","scientific","title","hook")]; s.add_parser("status"); b=s.add_parser("build-script"); b.add_argument("pid"); s.add_parser("approve").add_argument("pid"); g=a.parse_args()
    if g.c=="run": sys.exit(0 if run(g.pid,g.frm) else 1)
    if g.c=="approve": post.approve(g.pid); print("承認しました。コミットしてプッシュすると、投稿係が読めます")
    if g.c=="new": print(new(g.subject,g.scientific,g.title,g.hook))
    if g.c=="status":
        for p in db.q("SELECT * FROM projects"): print(p["pid"],p["status"],p["title"])
    if g.c=="build-script":
        import runpy; m=runpy.run_path(str(proj(g.pid)/"script.py")); save(proj(g.pid)/"script.json",{"main":m["MAIN"],"shorts":m["SHORT"]})
