from . import library
from .common import *
def used(pid):
    s=load(proj(pid)/"shots.json"); a={x["asset"] for k in("main","shorts") for v in s[k].values() for x in v if "asset" in x}
    return sorted(a|{t["asset"] for t in load(proj(pid)/"meta.json")["thumbnails"]})
def run(pid):
    o,m,sc=out(pid),cens(load(proj(pid)/"meta.json")),load(proj(pid)/"script.json"); refs=load(proj(pid)/"references.json"); u=used(pid); A={a:library.get(a) for a in u}
    save(o/"references.json",refs)
    save(o/"asset_licenses.json",{"footage":A,"audio":{"narration":{"credit":CFG["voice"]["credit"],"terms":"https://www.virvoxproject.com/voicevoxの利用規約","note":"個人利用はクレジット表記で商用可。企業が関わる場合は「ななはぴ」への事前確認が必要"},"bgm":library.bgm_info(pid) or "factory/audio.py による自作合成音","sfx":{"synth":"factory/audio.py による自作合成音","provided":CFG.get("sfx",{})}},"graphics":"factory/graphics.html による自作図解。国境線は Natural Earth(パブリックドメイン)","fonts":"Noto Sans JP / Dela Gothic One (SIL OFL 1.1)"})
    tidy=lambda l:"".join(l["text"].replace("/","").replace("|","").replace("*","").replace("!",""))
    (o/"title.txt").write_text(m["title"]+"\n"); (o/"hashtags.txt").write_text(" ".join(m["hashtags"])+"\n")
    (o/"script.txt").write_text("【本編】\n"+"\n".join(map(tidy,sc["main"]))+"\n\n【ショート】\n"+"\n".join(map(tidy,sc["shorts"]))+"\n")
    # 概要欄は短くする(チャンネル主の指定)。文献は references.json、写真の作者名と許諾は動画の画面右上と asset_licenses.json に残す
    b=library.bgm_info(pid); px=any(a["license"].lower()=="pixabay" for a in A.values()); lic=sorted({a["license"].upper() for a in A.values() if library.short_credit(a) and a["license"].lower()!="pixabay"})
    cr=[CFG["voice"]["credit"]]+([f'BGM:{b["title"]} / {b["author"]}'] if b else [])+([f'写真:iNaturalist({"・".join(lic)}、加工あり。作者名は画面右上に表示)'] if lic else [])+(["映像:Pixabay"] if px else [])
    # Instagram・TikTok用のキャプション
    (o/"caption_sns.txt").write_text(m["shorts_title"].replace("#Shorts","").strip()+"\n\n"+(m.get("shorts_description") or m["description"]).strip()+"\n\n"+"\n".join(cr)+"\n\n"+" ".join(m["hashtags"])+"\n")
    for name,head in(("description.txt",m["description"]),("description_shorts.txt",m.get("shorts_description") or m["description"])):
        (o/name).write_text(head.strip()+"\n\n"+"\n".join(cr)+"\n\n"+" ".join(m["hashtags"])+"\n")
