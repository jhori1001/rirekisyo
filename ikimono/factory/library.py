"""素材ライブラリ。許諾は商用利用・改変可のものだけ受け入れ、出典を必ず記録する。"""
import hashlib, json, re, time, urllib.request, urllib.error, urllib.parse, html, shutil, pathlib
from .common import *
IDX,FILES=ROOT/"library/assets.json",ROOT/"library/files"; UA={"User-Agent":"animal-video-asset-fetcher/1.0"}
def ok(lic):
    """NC(非商用)・ND(改変禁止)は不可。SAは動画全体の扱いに影響しうるため既定で不採用。"""
    l=lic.lower().strip(); return not re.search(r"\b(nc|nd|sa)\b",l.replace("-"," ")) and bool(re.match(r"(cc0|cc[- ]by\b|public domain|pdm|pexels|pixabay|original)",l))
def idx(): return load(IDX) if IDX.exists() else {}
def get(a):
    d=idx()
    if a not in d: raise KeyError(f"素材 {a} が library/assets.json にない")
    return d[a]
def short_credit(a):
    if a["license"].lower()=="pixabay" and re.search(r"[\uac00-\ud7a3]",a["author"]): return "PIXABAY"  # 書体にハングルが無く文字化けするため(Pixabayは作者名の表示が任意。出典は asset_licenses.json に残る)
    return None if re.match(r"(cc0|public|original)",a["license"].lower()) else f'{a["author"][:34]} / {a["license"].upper()}'
def bgm(pid):
    """meta.json の bgm、なければ config.json の bgm。出典と規約の記録がない音源は使わせない。"""
    m=proj(pid)/"meta.json"; b=(load(m).get("bgm") if m.exists() else None) or CFG.get("bgm")
    if not b: return None
    miss=[k for k in("file","title","author","source_url","terms_url") if not b.get(k)]
    if miss: raise RuntimeError(f"BGMの情報が不足: {miss}")
    p=ROOT/"library/bgm"/pathlib.Path(b["file"]).name
    if not p.exists(): raise RuntimeError(f"BGMファイルがない: {p}")
    return p
def bgm_info(pid): return (load(proj(pid)/"meta.json").get("bgm") or CFG.get("bgm")) if bgm(pid) else None
def dl(u,p):
    p.parent.mkdir(parents=True,exist_ok=True); t=p.with_name(p.name+".tmp")
    with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90) as r, open(t,"wb") as f: shutil.copyfileobj(r,f)
    t.replace(p)
def sha(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()
def ensure(a):
    m=get(a); p=FILES/m["file"]
    if not p.exists():
        dl(m["download_url"],p)
        if sha(p)!=m["sha1"]: p.unlink(); raise RuntimeError(f"{a}: 取得したファイルが記録と一致しない")
    return p
def add(aid,url,kind,author,license,license_url,source_url,title,species):
    if not ok(license): raise ValueError(f"許諾が不適合: {license}")
    ext=pathlib.Path(urllib.parse.urlparse(url).path).suffix.lower() or ".jpg"; p=FILES/(aid+ext)
    if not p.exists(): dl(url,p)
    d=idx(); d[aid]=dict(file=p.name,kind=kind,author=author,license=license,license_url=license_url,source_url=source_url,title=title,species=species,download_url=url,sha1=sha(p)); save(IDX,d)
_last=[0.]
def _j(u,tries=5):
    """1.5秒以上あけて順番に呼び、429は Retry-After に従う"""
    for i in range(tries):
        time.sleep(max(0,1.5-(time.time()-_last[0])))
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
        except urllib.error.HTTPError as e:
            if e.code!=429 or i==tries-1: raise
            time.sleep(min(60,int(e.headers.get("retry-after") or 5)+1+i*3))
        finally: _last[0]=time.time()
def commons(q,kind="bitmap",n=50):
    p=dict(action="query",format="json",generator="search",gsrsearch=f"filetype:{kind} {q}",gsrnamespace=6,gsrlimit=n,prop="imageinfo",iiprop="url|size|mime|extmetadata",iiurlwidth=640); o=[]
    for g in _j("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p)).get("query",{}).get("pages",{}).values():
        i=g["imageinfo"][0]; e=i["extmetadata"]; tx=lambda k:html.unescape(re.sub("<[^>]+>","",e.get(k,{}).get("value",""))).strip()
        o.append(dict(title=g["title"],license=tx("LicenseShortName"),license_url=tx("LicenseUrl"),author=re.sub(r"\s+"," ",tx("Artist"))[:80],url=i["url"],thumb=i.get("thumburl"),w=i["width"],h=i["height"],dur=i.get("duration"),page=i["descriptionurl"],desc=tx("ImageDescription")[:140]))
    return [x for x in o if ok(x["license"])]
def inat(taxon,n=100,page=1):
    p=dict(taxon_name=taxon,photo_license="cc0,cc-by",quality_grade="research",per_page=n,page=page,order_by="votes",captive="any"); o=[]
    for r in _j("https://api.inaturalist.org/v1/observations?"+urllib.parse.urlencode(p))["results"]:
        for h in r["photos"]:
            if h.get("license_code") in("cc0","cc-by"): d=h.get("original_dimensions") or {}; o.append(dict(title=f'{r["taxon"]["name"]} obs {r["id"]}',license=h["license_code"].replace("cc-by","CC BY 4.0").replace("cc0","CC0"),license_url={"cc0":"https://creativecommons.org/publicdomain/zero/1.0/","cc-by":"https://creativecommons.org/licenses/by/4.0/"}[h["license_code"]],author=r["user"].get("name") or r["user"]["login"],url=h["url"].replace("square","original"),thumb=h["url"].replace("square","medium"),w=d.get("width"),h=d.get("height"),page=r["uri"],desc=""))
    return o
