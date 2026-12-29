import json, os, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
PROJECTS, OUTPUT, FONTS = ROOT/"projects", ROOT/"output", ROOT/"assets/fonts"
FPS = 30
CFG = json.loads((ROOT/"config.json").read_text())
def load(p): return json.loads(pathlib.Path(p).read_text())
def save(p, o):
    p = pathlib.Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_name(p.name+".tmp"); t.write_text(json.dumps(o, ensure_ascii=False, indent=1)); os.replace(t, p)
def sh(*a, **k):
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True, **k)
    if r.returncode: raise RuntimeError(f"{a[0]} failed: {r.stderr[-1500:]}")
    return r
def proj(pid): return PROJECTS/pid
def out(pid): (OUTPUT/pid/"work").mkdir(parents=True, exist_ok=True); return OUTPUT/pid
