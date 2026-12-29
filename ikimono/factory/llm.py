"""台本工程のAI。手元の Claude Code(claude -p)を使うので追加のAPI契約は不要。執筆と評価は別セッションで実行する。"""
import json, re, subprocess
from . import db
from .common import *
def ask(prompt,tools="",timeout=900):
    a=["claude","-p","--output-format","json"]+(["--allowedTools",tools] if tools else ["--tools",""])
    r=subprocess.run(a,input=prompt,capture_output=True,text=True,timeout=timeout,cwd="/tmp")
    if r.returncode: raise RuntimeError("claude: "+(r.stderr or r.stdout)[-800:])
    t=json.loads(r.stdout)["result"]; m=re.search(r"```(?:json)?\s*(.*?)```",t,re.S); return json.loads(m[1] if m else t[t.index("{"):t.rindex("}")+1])
RULE=lambda:(ROOT/"planning/style_guide.md").read_text()+"\n"+(ROOT/"planning/goi.md").read_text()
def research(pid):
    s=load(proj(pid)/"plan.json"); save(proj(pid)/"references.json",ask(f'''生き物「{s["subject"]}」について動画用の事実をWeb検索で調べる。企画: {json.dumps(s,ensure_ascii=False)}
大学・論文・博物館・動物園・公的機関を優先し、衝撃的な主張は2つ以上の独立した出典で確認する。俗説は「俗説」と明記。検索で実際に確認できたことだけを書く。
JSONのみ返す: {{"短いID":{{"title":"","url":"","publisher":"","facts":["日本語で事実と数値"],"confidence":"high|medium|disputed"}}}}''',"WebSearch"))
def script(pid,fix=None):
    d=proj(pid); past=[p["title"] for p in db.q("SELECT title FROM projects WHERE pid!=?",pid)]; ex=(PROJECTS/"001_wombat/script.json").read_text()
    o=ask(f'''{RULE()}\n# 任務\n企画 {(d/"plan.json").read_text()}\n出典 {(d/"references.json").read_text()}\n過去動画 {past}
構成の異なる台本を内部で3案作り、最も笑える1案だけを磨いて返す。構成は台本規則の順番(特徴→長所→短所→一気にバカにする)を守り、過去と同じネタ・同じオチは使わない。出典にない事実は書かない。disputedは断定しない。
{"前回の指摘を必ず直す: "+json.dumps(fix,ensure_ascii=False)+" 前回の台本: "+(d/"script.json").read_text() if fix else ""}
形式の見本(文章やネタは真似しない): {ex}
JSONのみ: {{"titles":[10案],"title":"採用案","pattern":"","main":[...見本と同じ形...],"shorts":[...40秒以内・本編と別構成...]}}''')
    m=load(d/"meta.json") if (d/"meta.json").exists() else {}; m.update(titles=o["titles"],title=o["title"],pattern=o["pattern"]); save(d/"meta.json",m); save(d/"script.json",{"main":o["main"],"shorts":o["shorts"]})
ROLES={"動画企画担当":"クリックしたくなるか","エンタメ脚本家":"ツッコミ・語彙・テンポ・オチ","生物学ファクトチェッカー":"出典と一文ずつ照合し、誤り・誇張・根拠不足を指摘","動画編集担当":"映像化して面白いか","一般視聴者":"難しくないか・退屈しないか・最後まで見るか"}
def review(pid):
    d=proj(pid); o=ask(f'''あなたは執筆者とは別の審査会。甘い採点は禁止。{RULE()}
台本 {(d/"script.json").read_text()}\n出典 {(d/"references.json").read_text()}\nメタ {(d/"meta.json").read_text()}
映像の割り当て {(d/"shots.json").read_text() if (d/"shots.json").exists() else "未作成(映像は採点時に仮の5点とし、fatalにしない)"}
自作図解: {re.findall(r"^([a-z0-9]+)\(t,d\)",(ROOT/"factory/graphics.html").read_text(),re.M)}
役割ごとに評価: {json.dumps(ROLES,ensure_ascii=False)}
JSONのみ: {{"reviews":{{"役割":{{"good":"","problems":["修正必須の問題だけ"]}}}},"fatal":["科学的誤りなど点数に関係なく直すもの"],"scores":{{"タイトルの魅力":0,"冒頭のインパクト":0,"言葉選び":0,"毒舌とユーモアの自然さ":0,"話の展開":0,"オチの面白さ":0,"科学的な正確性":0,"ナレーションの品質":0,"映像と字幕の品質":0,"オリジナリティ":0}}}} 各10点満点。''')
    save(d/"review.json",o); return o
def write_and_review(pid,maxn=3):
    """最大3稿。基準に届かなければ、修正必須が少なく点が高い稿を残して人に渡す"""
    fix=best=None; d=proj(pid); F=("script.json","meta.json","review.json")
    for i in range(maxn):
        script(pid,fix); r=review(pid); t=sum(r["scores"].values()); db.log(pid,"script","info",f"第{i+1}稿 {t}点 fatal={r['fatal']}")
        if t>=90 and not r["fatal"]: return
        k=(-len(r["fatal"]),t)
        if best is None or k>best[0]: best=(k,i+1,{f:(d/f).read_text() for f in F})
        fix=r
    for f,x in best[2].items(): (d/f).write_text(x)
    raise RuntimeError(f"{maxn}稿とも90点未満。最良の第{best[1]}稿({best[0][1]}点・修正必須{-best[0][0]}件)を残した。台本を直すか、納得なら再実行して先へ進める")
def shots(pid):
    d=proj(pid); A=load(d/"candidates.json"); gfx=re.search(r"const S=|S=\{",(ROOT/"factory/graphics.html").read_text())
    save(d/"shots.json",ask(f'''台本に映像を割り当てる。形式の見本: {(PROJECTS/"001_wombat/shots.json").read_text()}
台本 {(d/"script.json").read_text()}\n使える素材(見た目の説明つき) {json.dumps(A,ensure_ascii=False)}
規則: 2〜5秒で切る。同じ素材は3回まで。ツッコミで punch か overlay。実在しない素材IDは禁止。kind=gfx の name は見本にある汎用図解のみ。JSONのみ。'''))
