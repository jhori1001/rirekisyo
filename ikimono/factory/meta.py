from . import library
from .common import *
def used(pid):
    s=load(proj(pid)/"shots.json"); a={x["asset"] for k in("main","shorts") for v in s[k].values() for x in v if "asset" in x}
    return sorted(a|{t["asset"] for t in load(proj(pid)/"meta.json")["thumbnails"]})
def run(pid):
    o,m,sc=out(pid),load(proj(pid)/"meta.json"),load(proj(pid)/"script.json"); refs=load(proj(pid)/"references.json"); u=used(pid); A={a:library.get(a) for a in u}
    save(o/"references.json",refs)
    save(o/"asset_licenses.json",{"footage":A,"audio":{"narration":{"credit":CFG["voice"]["credit"],"terms":"https://www.virvoxproject.com/voicevoxの利用規約","note":"個人利用はクレジット表記で商用可。企業が関わる場合は「ななはぴ」への事前確認が必要"},"bgm":library.bgm_info(pid) or "factory/audio.py による自作合成音","sfx":{"synth":"factory/audio.py による自作合成音","provided":CFG.get("sfx",{})}},"graphics":"factory/graphics.html による自作図解。国境線は Natural Earth(パブリックドメイン)","fonts":"Noto Sans JP / Dela Gothic One (SIL OFL 1.1)"})
    tidy=lambda l:"".join(l["text"].replace("/","").replace("|","").replace("*","").replace("!",""))
    (o/"title.txt").write_text(m["title"]+"\n"); (o/"hashtags.txt").write_text(" ".join(m["hashtags"])+"\n")
    (o/"script.txt").write_text("【本編】\n"+"\n".join(map(tidy,sc["main"]))+"\n\n【ショート】\n"+"\n".join(map(tidy,sc["shorts"]))+"\n")
    g={}  # 許諾ごとにまとめ、同じ出典は1回だけ書く(概要欄は5000バイトまで)
    for a in A.values():
        if library.short_credit(a): g.setdefault((a["license"],a.get("license_url") or ""),{})[f'・{a["author"]} {a["source_url"]}']=1
    cr="\n".join(f"[{l}] {u}".strip()+"\n"+"\n".join(v) for (l,u),v in g.items())
    b=library.bgm_info(pid); bg=f'▼BGM\n{b["title"]} / {b["author"]} {b["source_url"]}\n\n' if b else ""
    (o/"description.txt").write_text(f'''{m["description"].strip()}

▼ナレーション
{CFG["voice"]["credit"]}

{bg}▼参考文献
'''+"\n".join(f'・{r["title"]} {r["url"]}' for r in refs.values())+f'''

▼使用素材（トリミング・拡大・色調整などの加工をしています）
{cr}

▼制作について
音声は合成音声です。図解はイメージ・模式図を含みます。生き物への悪口は、すべて敬意の裏返しです。

{" ".join(m["hashtags"])}
''')
