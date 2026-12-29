#!/usr/bin/env python3
"""制作ダッシュボード: python dashboard.py → http://127.0.0.1:8080 (手元専用。外部公開しない)"""
import json, threading, time, re, csv, secrets
from flask import Flask, request, render_template, send_from_directory, redirect, abort, url_for, session
from factory import db, pipeline, library
from factory.common import *
app=Flask(__name__,template_folder=str(ROOT/"factory/templates")); app.secret_key=secrets.token_hex(16); BUSY=set(); LOCK=threading.Lock()
def pid_ok(p):
    if not re.fullmatch(r"[\w-]+",p) or not proj(p).is_dir(): abort(404)
    return p
@app.before_request
def csrf():
    if request.method=="POST" and request.form.get("k")!=session.get("k"): abort(403)
    session.setdefault("k",secrets.token_hex(8))
def rd(p): return load(p) if p.exists() else None
def info(pid):
    r=db.q("SELECT * FROM projects WHERE pid=?",pid)
    if not r: pipeline.register(pid); r=db.q("SELECT * FROM projects WHERE pid=?",pid)
    st={x["stage"]:x for x in db.q("SELECT * FROM stages WHERE pid=?",pid)}; r[0]["stages"]=[dict(name=n,**(st.get(n) or {"state":"todo","error":None,"secs":0})) for n,_,_ in pipeline.STAGES]; r[0]["busy"]=pid in BUSY; return r[0]
@app.get("/")
def home():
    ps=[info(p.name) for p in sorted(PROJECTS.iterdir()) if (p/"plan.json").exists()]
    ideas=[l.split("\t") for l in (ROOT/"planning/ideas.tsv").read_text().splitlines()]; have={(rd(PROJECTS/p["pid"]/"plan.json") or {}).get("subject") for p in ps}
    return render_template("home.html",ps=ps,ideas=sorted(ideas,key=lambda r:-int(r[5])),have=have,ups=db.q("SELECT * FROM uploads ORDER BY at DESC"),k=session["k"])
@app.post("/new")
def new(): f=request.form; return redirect(url_for("page",pid=pipeline.new(f["subject"],f["scientific"],f["title"],f["hook"])))
@app.get("/p/<pid>")
def page(pid):
    pid_ok(pid); d,o=proj(pid),OUTPUT/pid; c=rd(d/"candidates.json") or []; used=[]
    if (d/"shots.json").exists() and (d/"meta.json").exists():
        from factory import meta
        used=[dict(id=a,**library.get(a)) for a in meta.used(pid)]
    return render_template("project.html",p=info(pid),script=rd(d/"script.json"),refs=rd(d/"references.json") or {},review=rd(d/"review.json"),qr=rd(o/"quality_report.json"),meta=rd(d/"meta.json") or {},used=used,cand=c,files=sorted(f.name for f in o.iterdir() if f.is_file()) if o.exists() else [],scenes=rd(o/"scenes.json"),shots=(d/"shots.json").read_text() if (d/"shots.json").exists() else "",logs=db.q("SELECT * FROM log WHERE pid=? ORDER BY id DESC LIMIT 20",pid),v=int(time.time()),k=session["k"])
@app.get("/f/<pid>/<path:n>")
def f(pid,n): return send_from_directory(out(pid_ok(pid)),n)
@app.get("/a/<path:n>")
def a(n): return send_from_directory(library.FILES,n)
@app.post("/p/<pid>/run")
def run(pid):
    pid_ok(pid); frm=request.form.get("frm") or None
    def go():
        try: pipeline.run(pid,frm)
        finally: BUSY.discard(pid)
    with LOCK:
        if not BUSY: BUSY.add(pid); threading.Thread(target=go,daemon=True).start()
    return redirect(url_for("page",pid=pid))
@app.post("/p/<pid>/script")
def script(pid):
    p=proj(pid_ok(pid))/"script.json"; s=load(p); f=request.form
    for k in s:
        for l in s[k]:
            i=l["id"]; l["text"]=f[f"t_{k}_{i}"].strip(); l["read"]=f[f"r_{k}_{i}"].strip() or None; l["pause"]=float(f[f"p_{k}_{i}"]); sp=f[f"s_{k}_{i}"].strip(); l["speed"]=float(sp) if sp else None
    save(p,s)
    for n in ("factcheck","voice","main","shorts","metadata","qc","package"): db.stage(pid,n,"todo")
    return redirect(url_for("page",pid=pid)+"#script")
@app.post("/p/<pid>/shots")
def shots(pid): save(proj(pid_ok(pid))/"shots.json",json.loads(request.form["shots"])); [db.stage(pid,n,"todo") for n in("assets","main","shorts","metadata","qc","package")]; return redirect(url_for("page",pid=pid))
@app.post("/p/<pid>/approve")
def approve(pid):
    o=out(pid_ok(pid))/"quality_report.json"; q=load(o)
    if not q["hard_checks_passed"] or any(s["state"]!="done" for s in info(pid)["stages"]): abort(409,"未完了の工程か、不合格の検査がある")
    if q.get("pending"): abort(409,"承認前に解決が必要: "+" / ".join(q["pending"]))
    q["human_approval"]=time.strftime("%Y-%m-%d %H:%M"); q["verdict"]="完成(人が承認)"; save(o,q); db.status(pid,"完成"); return redirect(url_for("page",pid=pid))
@app.post("/p/<pid>/uploaded")
def uploaded(pid):
    if info(pid_ok(pid))["status"] not in("完成","投稿済み"): abort(409,"先に承認が必要")
    u=request.form["url"]
    if not u.startswith("https://"): abort(400)
    db.q("INSERT INTO uploads(pid,platform,url,at) VALUES(?,?,?,?)",pid,request.form["platform"],u,time.time()); db.status(pid,"投稿済み"); return redirect(url_for("page",pid=pid))
if __name__=="__main__": app.run("127.0.0.1",8080,threaded=True)
