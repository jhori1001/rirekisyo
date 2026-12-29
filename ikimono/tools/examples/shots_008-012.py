import sys,json,shutil,pathlib; sys.path.insert(0,'.')
from factory import library as L
from factory.common import save
S="work/"
C="2026-12-29 検索結果の抜粋で確認(ページ本文の直接閲覧は未実施)"
f=lambda t,u,p,fs,c="high":dict(title=t,url=u,publisher=p,facts=fs,confidence=c,checked=C)
RG=dict(grad=["#FF3A2E","#B00010","#3A0004"],glow="#000000")
class K:
    def __init__(s,pre): s.pre=pre; s.R=json.load(open(S+f"c_{pre}.json")); s.used=set()
    def __call__(s,i,z=(1,1.1),fo=(.5,.5),at=None,ov=None,**k):
        s.used.add(i); return {**dict(kind="photo",asset=f"{s.pre}_{i}",zoom=list(z),focus=list(fo)),**({} if at is None else dict(at=float(at))),**({} if ov is None else dict(overlay=ov if isinstance(ov,list) else [ov])),**k}
    def reg(s,extra=()):
        for i in sorted(s.used|set(extra)):
            r=s.R[i]; ext=pathlib.Path(r["url"].split("?")[0]).suffix.lower(); p=L.FILES/f"{s.pre}_{i}{ext}"
            if not p.exists(): shutil.copy(S+f"{s.pre}/{i}.jpg",p)
            L.add(f"{s.pre}_{i}",r["url"],"photo",r["author"],r["license"],r["license_url"],r["page"],r["title"],r["title"].split(" obs")[0])
G=lambda name_,at=None,**o:{**dict(kind="gfx",name=name_),**({} if at is None else dict(at=float(at))),**(dict(opt=o) if o else {})}
st=lambda t,at=.5,x=.25,y=.25,size=140:dict(type="stamp",text=t,at=at,x=x,y=y,size=size)
tag=lambda t,x=.2,y=.1:dict(type="tag",text=t,x=x,y=y)
im=lambda t,y=.78,size=205,**k:dict(type="impact",text=t,x=.5,y=y,size=size,**k)
B=dict(vignette=1.4,shake=1); BV=dict(vignette=1.2,shake=1)
T=lambda a,b,z=180,ys=(.62,.8):[im(a,ys[0],150,**RG),im(b,ys[1],z,**RG)]
V=lambda a,b,y=.42:[im(a,y,150,**RG),im(b,y+.09,150,**RG)]
tx=lambda a,b:[dict(t=a,size=150,x=.27,y=.22,color="#FFFFFF",rot=4),dict(t=b,size=190,x=.32,y=.8,color="#FFD91A",rot=4)]
def out(pid,k,plan,refs,main,sh,meta,th):
    d=pathlib.Path("projects")/pid; k.reg([t[0] for t in th]); save(d/"plan.json",plan); save(d/"references.json",refs); save(d/"shots.json",dict(main=main,shorts=sh))
    meta.update(title=plan["title"],pattern="特徴→長所→短所→特徴を全部使って一気にバカにする",gfx_head="ミス報告書",thumbnails=[dict(asset=f"{k.pre}_{i}",zoom=1.1,focus=list(fo),place=[.65,.5],text=tx(a,b),stamp=dict(t=s,x=.85,y=.17)) for i,fo,a,b,s in th]); save(d/"meta.json",meta)
which=sys.argv[1:] or ["gi","hi","pe","fl","cu"]
HT=lambda *a:["#"+x for x in a]+["#動物","#生き物","#雑学","#進化ミスってる"]
if "gi" in which:
    P=K("gi")
    main=dict(
 m01=[P(94,(1.08,1.13),(.5,.61),ov=T("キリンの水の飲み方が","下手すぎる",200,(.68,.86)))],
 m02=[P(113,(1,1.1),(.55,.3)),P(3,(1,1.1),(.45,.4),1,tag("対象：キリン")),P(107,(1,1.1),(.45,.4),2.2)],
 m03=[P(7,(1,1.1),(.6,.35)),G("num",1.2,top="キリンの心臓の重さ",n="約11キロ",sub=""),P(109,(1,1.1),(.45,.3),3)],
 m04=[P(39,(1,1.12),(.3,.45)),P(94,(1.1,1.25),(.45,.55),1.6)],
 m05=[P(47,(1,1.1),(.5,.45)),P(31,(1,1.1),(.45,.5),2),P(29,(1.1,1.25),(.5,.55),3.6)],
 m06=[P(37,(1,1.1),(.55,.35)),P(110,(1,1.1),(.5,.35),1.5),P(61,(1,1.1),(.5,.3),3)],
 m07=[P(61,(1.1,1.25),(.45,.3),ov=im("首が地面に届かない",size=190),**B)],
 m08=[P(63,(1,1.1),(.65,.5)),G("gdrink",1.7)],
 m09=[P(131,(1,1.1),(.5,.4)),P(131,(1.4,1.55),(.5,.5),1.6,st("宝の持ち腐れ",.3,.7,.22,115))],
 m10=[P(60,(1,1.12),(.45,.5)),P(62,(1,1.1),(.4,.55),2)],
 m11=[P(59,(1,1.1),(.35,.6)),P(60,(1.4,1.55),(.6,.5),1.5,st("みっともない",.5,.72,.2,120))],
 m12=[P(29,(1,1.1),(.5,.6)),P(59,(1.2,1.35),(.35,.7),1.8)],
 m13=[P(26,(1,1.1),(.45,.45)),P(26,(1.5,1.65),(.4,.4),1.6,st("要領悪い",.4,.78,.25,140))],
 m14=[P(63,(1.2,1.35),(.65,.45)),P(58,(1,1.1),(.55,.4),2),G("num",3.8,top="飲まずに水場を去る率",n="最も高い",sub="敵に狙われる哺乳類の中で")],
 m15=[P(32,(1,1.15),(.6,.4),ov=im("飲まずに帰る率1位",size=200),**B)],
 m15b=[P(87,(1,1.1),(.4,.5)),P(87,(1.4,1.55),(.45,.4),1.5,st("ビビり",.4,.78,.25,180))],
 m16=[P(21,(1,1.1),(.35,.2)),P(63,(1.4,1.55),(.62,.4),1.8,st("担当外",.4,.25,.25,140))],
 m17=[P(39,(1.3,1.45),(.25,.5)),P(56,(1,1.1),(.35,.4),1.7)],
 m18=[P(47,(1.2,1.35),(.55,.55)),P(62,(1.2,1.35),(.55,.6),1.8)],
 m19=[P(37,(1.2,1.35),(.55,.3)),P(59,(1.5,1.65),(.35,.75),1.8)],
 m20=[P(13,(1,1.1),(.55,.4)),P(35,(1,1.1),(.5,.45),1.7)],
 m21=[P(94,(1.2,1.35),(.45,.42),ov=im("キリンです",size=240),**B)])
    sh=dict(
 s01=[P(131,(1,1.05),(.5,.5),ov=V("キリンの","出産が雑すぎる",.72))],
 s02=[P(107,(1,1.1),(.42,.4)),P(113,(1,1.1),(.55,.3),1,tag("対象：キリン",.3,.2)),P(21,(1,1.1),(.4,.3),2.3)],
 s03=[P(116,(1,1.1),(.42,.5)),P(25,(1,1.1),(.55,.5),1.8)],
 s04=[P(126,(1,1.12),(.5,.5),ov=[im("赤ちゃんを",.6,170),im("落とす",.7,230)],**BV)],
 s05=[G("gbirth"),P(126,(1.3,1.45),(.45,.55),3.6)],
 s06=[P(103,(1.3,1.45),(.55,.5)),P(116,(1.4,1.55),(.45,.5),1.4,st("ガサツ",.3,.5,.27,170))],
 s07=[P(104,(1,1.1),(.55,.6)),P(66,(1,1.1),(.55,.4),1.5),P(95,(1,1.1),(.5,.5),2.8)],
 s08=[P(25,(1.3,1.45),(.6,.5)),P(96,(1,1.1),(.35,.5),1.6)],
 s09=[P(94,(1,1.12),(.47,.4),ov=im("キリンです",.66,190),**BV)])
    out("008_giraffe",P,dict(subject="キリン",scientific="Giraffa camelopardalis ほか",title="キリンの水の飲み方が下手すぎる",hook="首が長いのに地面に届かず、水場に来ても飲まずに去る率が最も高い"),dict(
 sdzoo=f("Giraffe","https://animals.sandiegozoo.org/node/66","San Diego Zoo",["オスは最大5.5m、メスは最大4.3m","へその緒が短く、出産の途中で切れて赤ちゃんは地面に落ちる","赤ちゃんは約1時間で立って歩ける","水分の多い葉を食べるので長く水を飲まずにいられる"]),
 heart=f("Giraffes: Facts","https://www.livescience.com/27336-giraffes.html","Live Science",["サンディエゴ動物園によると心臓は長さ約0.6m、重さ約11kg"]),
 bp=f("How do giraffes cope with high blood pressure?","https://www.discoverwildlife.com/mammals/giraffes-high-blood-pressure","BBC Wildlife",["血圧は200〜250mmHgで、多くの哺乳類の2倍以上。頭まで血を送るため"]),
 tongue=f("Giraffe Fact Sheet","https://www.pbs.org/wnet/nature/blog/giraffe-fact-sheet","PBS Nature",["舌は約18インチ(46cm)。葉を巻き取って食べる"]),
 mental=f("20 things you might not know about giraffes","https://www.mentalfloss.com/article/56318/20-things-you-might-not-know-about-giraffes","Mental Floss",["走る速さの記録は時速34.7マイル(56km)","蹴りはライオンに大ケガを負わせ、殺すこともあるとされる"],"medium"),
 drink=f("Watch incredible close-up footage of a giraffe doing the splits just to take a sip of water","https://www.discoverwildlife.com/mammals/watch-giraffe-drinking","BBC Wildlife",["首は脚より短く、立ったままでは地面に届かない。前脚を大きく開いて水を飲む","飲んでいる間は無防備で、捕食者に狙われやすい","獲物になる哺乳類の中で、水場から飲まずに去る率が最も高い"]),
 natgeo=f("Giraffe","https://www.nationalgeographic.com/animals/mammals/facts/giraffe","National Geographic",["キリンは世界一背の高い哺乳類","母親は立ったまま産み、赤ちゃんは5フィート(約1.5m)以上の高さから地面に落ちる"])),main,sh,
 dict(titles=["キリンの水の飲み方が下手すぎる","キリンの首が役に立たなすぎる","キリンの脚が長すぎる","キリンの出産が雑すぎる","キリンの警戒心が強すぎる","キリンの体が不便すぎる","キリンの心臓が重すぎる","キリンの飲む姿勢がひどすぎる","キリンの度胸がなさすぎる","キリンの舌が長すぎる"],shorts_title="キリンの出産が雑すぎる #Shorts",hashtags=HT("キリン"),
  description="11キロの心臓と45センチの舌を持つ、世界一背の高い動物。\nところが、立ったままでは首が地面に届かないので、前脚を大きく開いた格好で水を飲みます。\n水場から飲まずに去る率まで高いと報告されている、残念なキリンを解説しました。\n\n※背の高さはオスの最大値です。「飲まずに去る率が最も高い」は、敵に狙われる哺乳類と比べた報告です。蹴りの強さは広く紹介されている話です。",
  shorts_description="キリンのお母さんは立ったまま出産します。\n赤ちゃんの人生は、1.5メートル以上の高さからの落下で始まります。\n\n※背の高さはメスの最大値です。立つまでの時間には個体差があります。"),
 [(94,(.45,.42),"水に","届かない","首足らず"),(60,(.35,.5),"股を","全開","下手"),(131,(.5,.4),"首が","届かない","役立たず")])
if "hi" in which:
    P=K("hi")
    main=dict(
 m01=[P(33,(1.42,1.48),(.4,.52),ov=T("カバのウンコが","迷惑すぎる",220,(.68,.86)))],
 m02=[P(157,(1,1.1),(.5,.5)),P(162,(1,1.1),(.5,.5),1.2,tag("対象：カバ")),P(24,(1,1.1),(.5,.45),2.6)],
 m03=[P(78,(1.1,1.25),(.5,.5)),P(16,(1,1.12),(.5,.5),1.4),P(170,(1,1.1),(.5,.45),3)],
 m04=[P(151,(1,1.1),(.6,.5)),P(71,(1.1,1.25),(.4,.5),1.8)],
 m05=[P(104,(1.3,1.5),(.5,.6)),P(82,(1,1.1),(.5,.6),2.4)],
 m06=[P(163,(1,1.1),(.6,.4)),P(67,(1,1.1),(.5,.5),1.8)],
 m07=[P(162,(1.3,1.45),(.25,.5),ov=im("ウンコをまき散らす",size=190),**B)],
 m08=[G("hspray"),P(103,(1,1.1),(.5,.45),4)],
 m09=[P(24,(1.1,1.25),(.35,.5)),P(103,(1.5,1.65),(.22,.38),1.4,st("品性ゼロ",.3,.75,.25,150))],
 m10=[P(170,(1.1,1.25),(.5,.4)),G("flow",1.8,top="フンの行き先",items=[["立場の\n弱いオス"],["フン","#C9A56A"],["強いオスの\n顔面","#F2B8A0"]],sub=""),P(171,(1,1.1),(.4,.45),4.2)],
 m11=[P(66,(1,1.1),(.45,.45)),P(66,(1.5,1.65),(.44,.4),1.3,st("無礼者",.3,.78,.25,150))],
 m12=[P(39,(1,1.1),(.5,.5)),G("num",2.2,top="マラ川のカバが1日に出すフン",n="8500キロ",sub="4000頭以上の合計"),P(69,(1,1.1),(.5,.5),4.4)],
 m13=[P(97,(1,1.1),(.5,.5)),P(97,(1.4,1.55),(.6,.45),1.4,st("自分勝手",.3,.25,.25,170))],
 m14=[G("flow",top="川で起きること",items=[["フンが\nたまる","#C9A56A"],["酸素が\n減る"],["増水で\n流れる"]],sub="下流の魚が巻き込まれる"),P(98,(1,1.12),(.5,.5),2.8),P(69,(1.3,1.45),(.4,.5),4.6)],
 m15=[P(5,(1,1.12),(.5,.5),ov=im("ウンコで魚が窒息",size=200),**B)],
 m15b=[P(61,(1,1.1),(.5,.5)),P(61,(1.4,1.55),(.5,.45),1.3,st("迷惑住民",.3,.75,.22,140))],
 m16=[P(78,(1.3,1.45),(.45,.5)),P(98,(1.2,1.35),(.5,.4),1.8)],
 m17=[P(47,(1,1.1),(.5,.5)),P(38,(1,1.1),(.45,.45),1.8,st("配慮なし",.6,.75,.75,130))],
 m18=[P(154,(1,1.1),(.6,.5)),P(39,(1.3,1.45),(.5,.4),1.8)],
 m19=[P(175,(1,1.1),(.5,.5)),P(162,(1.2,1.35),(.3,.5),1.9)],
 m20=[P(176,(1,1.1),(.5,.5)),P(42,(1,1.1),(.4,.45),1.6)],
 m21=[P(99,(1.2,1.35),(.45,.35),ov=im("カバです",size=250),**B)])
    sh=dict(
 s01=[P(84,(1.17,1.24),(.42,.62),ov=V("カバの泳ぎ方が","インチキすぎる",.7))],
 s02=[P(149,(1,1.1),(.5,.6)),P(33,(1,1.1),(.5,.45),1.4,tag("対象：カバ",.3,.2)),P(39,(1,1.1),(.5,.5),2.8)],
 s03=[P(82,(1,1.1),(.45,.6)),P(61,(1,1.1),(.55,.5),1.8)],
 s04=[P(9,(1.2,1.35),(.55,.5),ov=[im("実は",.6,170),im("泳げない",.7,220)],**BV)],
 s05=[G("hwalk")],
 s06=[P(154,(1,1.1),(.62,.5)),P(154,(1.4,1.55),(.65,.45),1.4,st("ハッタリ",.3,.5,.27,150))],
 s07b=[P(33,(1.3,1.45),(.45,.5)),P(149,(1.2,1.35),(.5,.6),1.5)],
 s08=[P(59,(1,1.1),(.6,.5)),P(71,(1.1,1.25),(.42,.5),1.7)],
 s09=[P(84,(1.3,1.5),(.4,.55),ov=im("カバです",.66,200),**BV)])
    out("009_hippo",P,dict(subject="カバ",scientific="Hippopotamus amphibius",title="カバのウンコが迷惑すぎる",hook="尻尾を高速で振ってフンをまき散らし、川の酸素を減らして魚の大量死につながる"),dict(
 ielc=f("Hippopotamus Fact Sheet: Physical Characteristics","https://ielc.libguides.com/sdzg/factsheets/hippopotamus/characteristics","San Diego Zoo Wildlife Alliance Library",["平均体重はオスが約1546kg、メスが約1385kg"]),
 behav=f("Hippopotamus Fact Sheet: Behavior","https://ielc.libguides.com/sdzg/factsheets/hippopotamus/behavior","San Diego Zoo Wildlife Alliance Library",["立場の弱いオスは、優位なオスの顔に向けてフンを飛ばすことがよくある","ナワバリの境目でオス同士がフンを浴びせ合う"]),
 sdzoo=f("Hippo","https://animals.sandiegozoo.org/node/111","San Diego Zoo",["犬歯の長さは51cm","陸上では時速24km"]),
 az=f("Inside the World of the Hippopotamus","https://a-z-animals.com/blog/inside-the-world-of-the-hippopotamus/","A-Z Animals",["噛む力はライオンの約3倍とされる"],"medium"),
 natgeo=f("Hippopotamus","https://www.nationalgeographic.com/animals/mammals/facts/hippopotamus","National Geographic",["赤い油のような液体を出し、皮膚を潤し日焼けと細菌から守る","1日最大16時間を水の中で過ごす","息は最長約5分止められる"]),
 spray=f("Why Do Hippos Spray Poop?","https://biologyinsights.com/why-do-hippos-spray-poop-the-science-behind-the-behavior/","Biology Insights",["オスは短く平たい尻尾を素早く振り、フンを最大約2mまき散らす。ナワバリの印とされる"],"medium"),
 yale=f("The plural of hippo? Well, one very dirty river","https://news.yale.edu/2018/05/16/plural-hippo-well-one-very-dirty-river","Yale University",["ケニアのマラ川には4000頭以上のカバがいて、毎日約8500kgのフンを出す","たまったフンが酸素を減らし、増水で下流へ流れて魚の大量死につながる"]),
 live=f("Hippo Poop Suffocates Fish","https://www.livescience.com/62593-hippo-poop-suffocates-fish.html","Live Science",["カバのフンで川の酸素が減り、魚が窒息して死ぬ"]),
 ifaw=f("Hippopotamuses","https://www.ifaw.org/international/animals/hippopotamuses","IFAW",["泳ぐことも浮くこともできず、水の底を歩いて移動する"])),main,sh,
 dict(titles=["カバのウンコが迷惑すぎる","カバのトイレがひどすぎる","カバの尻尾が危険すぎる","カバの挨拶が汚すぎる","カバの泳ぎ方がインチキすぎる","カバのフンが多すぎる","カバの川の使い方が雑すぎる","カバのご近所づきあいがひどすぎる","カバの牙が長すぎる","カバの品がなさすぎる"],shorts_title="カバの泳ぎ方がインチキすぎる #Shorts",hashtags=HT("カバ"),
  description="50センチの牙と1500キロの巨体を持つカバ。\nところが、尻尾を高速で振ってフンをまき散らし、川の酸素まで減らしてしまいます。\n魚まで巻き込む、カバのトイレ事情を解説しました。\n\n※フンをまき散らすのは主にオスで、ナワバリの印と考えられています。魚が巻き込まれる話は、ケニアのマラ川での研究です。走る速さには諸説あり、ここではサンディエゴ動物園の数字を使っています。",
  shorts_description="1日最大16時間も水の中にいるカバ。\n実は泳げず、水の底を歩いているだけです。\n\n※16時間は最も長い時の値です。"),
 [(99,(.45,.35),"ウンコが","迷惑","公害"),(162,(.4,.5),"毎日","8500キロ","マラ川"),(78,(.5,.4),"魚が","窒息","カバのせい")])
if "pe" in which:
    P=K("pe")
    main=dict(
 m01=[P(42,(1.55,1.62),(.5,.28),ov=T("ペンギンの治安が","悪すぎる",220,(.68,.86)))],
 m02=[P(83,(1,1.1),(.45,.5)),P(65,(1,1.1),(.45,.35),1.2,tag("対象：アデリーペンギン",.27)),P(27,(1,1.1),(.5,.3),2.6),P(33,(1,1.1),(.6,.45),4)],
 m03=[P(1,(1,1.12),(.4,.5)),P(125,(1,1.1),(.6,.55),1.8)],
 m04=[P(123,(1,1.1),(.5,.6)),P(49,(1,1.1),(.6,.5),2),P(61,(1,1.1),(.5,.5),3.6)],
 m05=[P(96,(1,1.1),(.5,.5)),P(97,(1,1.1),(.5,.55),1.8),P(0,(1,1.1),(.5,.45),3.4)],
 m06=[P(82,(1,1.1),(.5,.5)),P(77,(1,1.1),(.5,.5),1.6),P(68,(1,1.1),(.4,.45),3.2)],
 m07=[P(68,(1.3,1.45),(.35,.4),ov=im("隣の巣から石を盗む",size=190),**B)],
 m08=[P(43,(1,1.1),(.5,.55)),G("steal",2.2),P(98,(1,1.1),(.5,.6),5)],
 m09=[P(48,(1,1.1),(.55,.4)),P(110,(1,1.1),(.5,.4),1.6,st("現行犯",.4,.75,.25,130))],
 m10=[P(80,(1,1.1),(.5,.45)),P(51,(1,1.1),(.5,.5),1.7),P(55,(1,1.1),(.4,.5),3.4)],
 m11=[P(45,(1,1.1),(.5,.45)),P(45,(1.4,1.55),(.45,.4),1.4,st("常習犯",.4,.78,.25,140))],
 m12=[P(69,(1,1.1),(.5,.5)),G("ring",1.8),P(119,(1,1.1),(.5,.5),4.4)],
 m13=[P(7,(1,1.1),(.5,.5)),P(31,(1,1.1),(.5,.5),1.4,st("外側狙い",.4,.28,.2,130))],
 m14=[P(121,(1,1.1),(.5,.55)),P(55,(1.2,1.35),(.4,.5),2.2),G("num",4.6,top="1998年に報告された行動",n="石を持ち帰り",sub="交尾の後に石を持ち帰ったメスがいた")],
 m15=[P(82,(1.3,1.5),(.55,.4),ov=im("浮気して石を持ち帰る",size=175),**B)],
 m15b=[P(121,(1.4,1.55),(.75,.45)),P(34,(1,1.1),(.4,.5),1.6,st("お持ち帰り",.4,.72,.22,130))],
 m16=[P(1,(1.3,1.5),(.35,.5)),P(118,(1,1.1),(.5,.65),1.7)],
 m17=[P(123,(1.3,1.45),(.6,.55)),P(13,(1,1.1),(.55,.5),1.8)],
 m18=[P(97,(1.2,1.35),(.55,.6)),P(43,(1.3,1.45),(.5,.7),1.8,st("盗品",.4,.78,.22,160))],
 m19=[P(33,(1.2,1.35),(.65,.4)),P(109,(1,1.1),(.5,.4),1.6,st("腹黒",.5,.25,.75,170))],
 m20=[P(49,(1.3,1.45),(.65,.5)),P(80,(1.3,1.45),(.45,.45),1.7)],
 m21=[P(110,(1.2,1.35),(.45,.35),ov=im("アデリーペンギンです",size=180),**B)])
    sh=dict(
 s01=[P(43,(1.95,2.05),(.45,.35),ov=V("ペンギンのフンが","飛びすぎる",.66))],
 s02=[P(68,(1,1.1),(.35,.4)),P(0,(1,1.1),(.3,.4),1.6,tag("対象：アデリーペンギン",.4,.2)),P(98,(1,1.1),(.5,.6),3.2)],
 s03=[P(96,(1,1.1),(.55,.6)),P(97,(1,1.1),(.6,.5),1.6),P(74,(1,1.1),(.5,.5),3)],
 s04=[P(77,(1,1.15),(.5,.5),ov=[im("フンを",.6,190),im("発射する",.7,220)],**BV)],
 s05=[G("shoot")],
 s06=[P(61,(1,1.1),(.5,.5)),P(61,(1.4,1.55),(.75,.45),1.4,st("後始末最悪",.3,.5,.27,140))],
 s07=[G("vs",a="身長",an="70cm",b="飛距離",bn="40cm",sub="アデリーペンギンの場合"),P(119,(1,1.1),(.2,.6),2.6)],
 s07b=[P(43,(1.3,1.45),(.5,.6)),P(13,(1,1.1),(.55,.5),1.3)],
 s08=[P(74,(1.2,1.35),(.5,.5)),P(65,(1,1.1),(.45,.4),1.7)],
 s09=[P(42,(1,1.12),(.5,.4),ov=im("アデリーペンギンです",.66,150),**BV)])
    out("010_penguin",P,dict(subject="アデリーペンギン",scientific="Pygoscelis adeliae",title="ペンギンの治安が悪すぎる",hook="巣の石を隣から盗むのが当たり前。浮気して石を持ち帰る例まで報告されている"),dict(
 sun=f("Stone thieves on Ross Island","https://antarcticsun.usap.gov/science/4684","The Antarctic Sun (USAP)",["隣の巣から石を盗むのは普通に見られる行動。見つかるとつつかれ、追われ、翼で叩かれる","群れの外側の巣が狙われやすい"]),
 nsf=f("Adélie penguin nest stone theft (2021)","https://par.nsf.gov/servlets/purl/10278376","NSF Public Access Repository",["ロス島の20の小群の調査。外側の巣は石を取られそうになる回数が多く、盗みの成功率も高い"]),
 calif=f("Material Girls","https://researcharchive.calacademy.org/calwild/2004spring/stories/materialgirls.html","California Academy of Sciences",["石を積んだ巣は、卵を雪解け水や湿気から守る"]),
 auk=f("Female Adélie Penguins acquire nest material from extrapair males after engaging in extrapair copulations","https://sora.unm.edu/sites/default/files/journals/auk/v115n02/p0526-p0528.pdf","The Auk (1998, Hunter & Davis)",["メスがつがい以外のオスと交尾した後、そのオスの巣から石を持ち帰る例が観察された"]),
 aad=f("Adélie penguin","https://www.antarctica.gov.au/about-antarctica/animals/penguins/adelie-penguin/","Australian Antarctic Division",["最大約175mまで潜れるが、普段は70mより浅い所で食べる","氷が割れていない時は、海まで50km以上歩くことがある","両親が交代で卵やヒナを守り、エサを取りに行く"]),
 cool=f("Adelie Penguins","https://coolantarctica.com/Antarctica%20fact%20file/wildlife/adelie-penguin.php","Cool Antarctica",["背の高さは平均70cm"],"medium"),
 body=f("Adelie penguin","https://nzbirdsonline.org.nz/assets/95597/1691727472-041_adelie-20penguin.pdf","New Zealand Birds Online",["体重はオスが約5.0kg、メスが約4.6kg"]),
 poo03=f("Pressures produced when penguins pooh: calculations on avian defaecation","https://link.springer.com/article/10.1007%2Fs00300-003-0563-3","Polar Biology (2003)",["ヒゲペンギンとアデリーペンギンは、巣の外へ尻を向けてフンを約40cm飛ばす。圧力は10〜60kPaと計算された"])),main,sh,
 dict(titles=["ペンギンの治安が悪すぎる","ペンギンの手癖が悪すぎる","ペンギンの巣の材料が怪しすぎる","ペンギンの恋愛が乱れすぎている","ペンギンのフンが飛びすぎる","ペンギンのご近所トラブルが多すぎる","ペンギンの腹が黒すぎる","ペンギンの盗みが当たり前すぎる","ペンギンの石への執着が強すぎる","ペンギンの学習能力がなさすぎる"],shorts_title="ペンギンのフンが飛びすぎる #Shorts",hashtags=HT("ペンギン"),
  description="175メートルも潜り、50キロ以上も歩く働き者のアデリーペンギン。\nところが、巣に使う石を、隣の家からも盗みます。\n浮気をして石を持ち帰る例まで報告されている、治安の悪い群れを解説しました。\n\n※数字は最大値や平均で、いつもこうとは限りません。交尾の後に石を持ち帰る話は、1998年の論文で報告された一部のメスの行動です。",
  shorts_description="アデリーペンギンは、巣の外へ尻を向けてフンを発射します。\n飛距離は約40センチ。身長の半分以上です。\n\n※背の高さは平均、飛距離は2003年の論文の値です。"),
 [(42,(.5,.3),"石を","盗む","常習犯"),(110,(.5,.4),"治安が","最悪","犯罪者"),(68,(.4,.45),"隣の","石","泥棒")])
if "fl" in which:
    P=K("fl")
    main=dict(
 m01=[P(203,(2.15,2.25),(.8,.2),ov=T("フラミンゴの住む場所が","ひどすぎる",210,(.68,.86)))],
 m02=[P(201,(1,1.1),(.6,.4)),P(47,(1,1.1),(.5,.45),1.2,tag("対象：フラミンゴ")),P(12,(1,1.1),(.5,.5),2.6)],
 m03=[P(239,(1,1.1),(.5,.4)),P(195,(1,1.1),(.5,.4),1.7),P(13,(1,1.1),(.6,.6),3.8)],
 m04=[P(130,(1,1.1),(.55,.45)),G("flow",1.6,top="塩の捨て方",items=[["しょっぱい\n水","#A9D3E8"],["頭の腺で\n塩を集める"],["鼻から\n捨てる"]],sub=""),P(18,(1,1.1),(.5,.45),4.2)],
 m05=[P(80,(1,1.1),(.5,.5)),G("num",1.8,top="ヒナに飲ませるミルクの色",n="真っ赤",sub="オスもメスも出す")],
 m06=[P(206,(1,1.1),(.55,.45)),P(218,(1,1.1),(.5,.5),1.7),P(266,(1,1.1),(.5,.4),3.4)],
 m07=[P(221,(1,1.12),(.5,.5),ov=im("肌が焼ける湖で子育て",size=180),**B)],
 m08=[P(277,(1,1.1),(.5,.5)),G("num",2,top="ナトロン湖のアルカリ性",n="pH10.5",sub="アンモニア水に近い強さ(最大)"),P(212,(1,1.1),(.5,.5),4.4)],
 m09=[P(251,(1,1.1),(.6,.35)),P(199,(1,1.12),(.5,.5),1.6,st("危機感ゼロ",.4,.7,.22,125))],
 m10=[G("num",top="湖の泥の温度(最高)",n="50度",sub="")],
 m11=[P(198,(1,1.1),(.6,.5)),P(198,(1.4,1.55),(.55,.6),1.5,st("罰ゲーム",.3,.22,.25,150))],
 m12=[P(228,(1,1.1),(.5,.5)),G("pie",1.2,top="世界のコフラミンゴが生まれる場所",k=.75,a="ナトロン湖",az=38,n="約75%",nz=84,sub="が生まれる"),],
 m13=[P(260,(1,1.1),(.4,.35)),P(260,(1.3,1.45),(.4,.25),1.4,st("最悪",.3,.78,.25,190))],
 m14=[P(223,(1,1.1),(.5,.5)),P(203,(1.2,1.35),(.45,.8),1.7),P(200,(1,1.1),(.4,.5),3.6)],
 m15=[P(201,(1.3,1.45),(.35,.8),ov=im("脚にウンコをかける",size=190),**B)],
 m15b=[P(193,(1,1.1),(.6,.35)),P(193,(1.6,1.8),(.57,.25),1.4,st("汚い",.3,.8,.25,170))],
 m16=[P(239,(1.3,1.45),(.5,.35)),P(221,(1.2,1.35),(.5,.5),1.7)],
 m17=[P(131,(1,1.1),(.55,.45)),P(242,(1,1.1),(.5,.45),1.7)],
 m18=[P(260,(1.1,1.25),(.45,.4)),P(277,(1.3,1.45),(.5,.55),1.9)],
 m19=[P(214,(1,1.1),(.5,.45)),P(268,(1,1.1),(.5,.45),1.7)],
 m20=[P(226,(1,1.1),(.6,.35)),P(211,(1,1.1),(.4,.45),1.7)],
 m21=[P(196,(1.1,1.25),(.6,.25),ov=im("フラミンゴです",size=220),**B)])
    sh=dict(
 s01=[P(130,(1.35,1.45),(.6,.45),ov=V("フラミンゴの","ピンクが嘘すぎる",.66))],
 s02=[P(47,(1,1.1),(.55,.45)),P(195,(1,1.1),(.55,.4),1.5,tag("対象：フラミンゴ",.35,.2)),P(80,(1,1.1),(.55,.5),3)],
 s03=[P(111,(1,1.1),(.5,.5)),P(203,(1,1.1),(.6,.35),1.8)],
 s04=[P(202,(1,1.12),(.3,.55),ov=[im("エサで",.6,190),im("染まっただけ",.7,180)],**BV)],
 s05=[P(260,(1,1.1),(.4,.4)),G("flow",1.4,top="ピンクになるまで",items=[["灰色の\nヒナ","#C9CCD1"],["藻や\n小エビ","#F2B8A0"],["ピンクの\n大人","#F58FA0"]],sub="エサの色素がたまる")],
 s06=[P(129,(1.2,1.35),(.45,.5)),P(131,(1,1.1),(.62,.45),1.3,st("元は灰色",.3,.3,.27,140))],
 s07b=[P(114,(1,1.1),(.6,.5)),P(268,(1.1,1.25),(.5,.5),1.8)],
 s08=[P(48,(1,1.1),(.42,.4)),P(196,(1,1.1),(.55,.4),1.5)],
 s09=[P(132,(1,1.12),(.6,.45),ov=im("フラミンゴです",.66,180),**BV)])
    out("011_flamingo",P,dict(subject="フラミンゴ",scientific="Phoeniconaias minor / Phoenicopterus roseus",title="フラミンゴの住む場所がひどすぎる",hook="アンモニア水に近いアルカリ性の湖で、世界のコフラミンゴの約75%が生まれる"),dict(
 zoo10=f("10 things you didn't know about flamingos","https://www.smithsonianmag.com/blogs/national-zoo-conservation-biology-institute/2021/07/13/10-things-you-didnt-know-about-flamingos/","Smithsonian's National Zoo",["フラミンゴは6種類","両親とも真っ赤なミルク(素嚢乳)を出してヒナに口移しで与える"]),
 leg=f("Scientists Pinpoint How A Flamingo Balances On One Leg","https://www.npr.org/sections/thetwo-way/2017/05/25/530046238/scientists-pinpoint-how-a-flamingo-balances-on-one-leg","NPR / Biology Letters (2017)",["片足立ちは筋力をほとんど使わない。死んだ体でも片足で立たせることができた"]),
 salt=f("Wading in rising waters: East Africa's flamingos","https://www.nathab.com/blog/wading-in-rising-waters-east-africas-flamingos-face-uncertain-future","Natural Habitat Adventures",["真水がない時は、頭にある腺で余分な塩を取り除き、鼻から外へ出せる"],"medium"),
 smith=f("The Deadly Lake Where 75 Percent of the World's Lesser Flamingos Are Born","https://www.smithsonianmag.com/travel/flamingos-find-life-among-death-180959265/","Smithsonian Magazine",["ナトロン湖で世界のコフラミンゴの約75%が生まれる","水は皮膚や目を焼くほどの強いアルカリ性"]),
 nasa=f("Lake Natron, Tanzania","https://earthobservatory.nasa.gov/IOTD/view.php?id=3042","NASA Earth Observatory",["雨の量によってpHは9〜10.5になり、アンモニア水に近いアルカリ性","泥の温度は最高50度"]),
 skin=f("Flamingos Thrive in a Hostile Home","https://discovermagazine.com/planet-earth/flamingos-thrive-in-a-hostile-home","Discover Magazine",["厚い皮膚とうろこのある脚のおかげで、強いアルカリ性の水でもやけどをしない"]),
 poop=f("7 Strange Ways Animals Beat the Heat","https://www.discovermagazine.com/7-strange-ways-animals-beat-the-heat-44034","Discover Magazine",["フラミンゴや一部のコウノトリなど脚の長い鳥は、自分の脚にフンや尿をかけ、蒸発する時の熱で体を冷やす"]),
 natron=f("Lake Natron","https://en.wikipedia.org/wiki/Lake_Natron","Wikipedia",["強いアルカリ性の環境が、巣に近づこうとする捕食者を防ぐ"],"medium"),
 pink=f("Why Are Flamingos Pink?","https://www.livescience.com/32968-why-are-flamingos-pink.html","Live Science",["孵った時は灰色。藻や小さなエビなどに含まれるカロテノイドという色素でピンクになる"]),
 zoo=f("Causes of Color: Flamingos","https://www.webexhibits.org/causesofcolor/7D.html","WebExhibits",["色素が足りないと白か薄いピンクになるため、動物園ではエサに色素やエビを加える"]),
 makeup=f("Flamingos Apply Makeup to Impress Mates","https://www.nationalgeographic.com/animals/article/101110-flamingos-makeup-mating-science-animals","National Geographic (2010)",["スペインのオオフラミンゴの研究。尾の付け根の腺から出る色素入りの油を羽に塗り、繁殖期に回数が増える"])),main,sh,
 dict(titles=["フラミンゴの住む場所がひどすぎる","フラミンゴの家が事故物件すぎる","フラミンゴの冷やし方が汚すぎる","フラミンゴの神経が図太すぎる","フラミンゴのピンクが嘘すぎる","フラミンゴの湖が危険すぎる","フラミンゴの子育て環境がひどすぎる","フラミンゴの化粧が濃すぎる","フラミンゴの脚が頑丈すぎる","フラミンゴの趣味が悪すぎる"],shorts_title="フラミンゴのピンクが嘘すぎる #Shorts",hashtags=HT("フラミンゴ"),
  description="片足で完璧に立てて、塩まで体の外に出せる高性能な鳥、フラミンゴ。\nところが、アフリカのコフラミンゴが子育てをするのは、肌が焼けるほどの湖です。\n事故物件にしか見えない家選びを解説しました。\n\n※湖の話は、タンザニアのナトロン湖とコフラミンゴのことです。pHと泥の温度は最も高い時の値です。脚の皮膚は丈夫で、この水でも平気だとされています。",
  shorts_description="フラミンゴのピンクは、エサの色素で染まったもの。\n生まれた時は灰色です。\n\n※羽に油を塗る「化粧」は、スペインのオオフラミンゴの研究で報告されたものです。"),
 [(201,(.6,.4),"家が","事故物件","湖"),(130,(.55,.45),"肌が","焼ける","pH10.5"),(239,(.5,.4),"脚に","ウンコ","冷却法")])
if "cu" in which:
    P=K("cu")
    main=dict(
 m01=[P(48,(1.85,1.92),(.72,.25),ov=T("カッコウの子育てが","人任せすぎる",200,(.68,.86)))],
 m02=[P(48,(1,1.1),(.6,.2)),P(37,(1,1.1),(.55,.4),1.2,tag("対象：カッコウ")),P(104,(1,1.1),(.4,.5),2.6)],
 m03=[P(38,(1,1.12),(.5,.4)),P(86,(1,1.12),(.45,.45),1.8),P(181,(1.1,1.25),(.5,.4),3.4)],
 m04=[P(168,(1,1.1),(.5,.45)),G("num",1.6,top="1シーズンに産む卵",n="最大25個",sub="")],
 m05=[P(169,(1,1.1),(.4,.35)),G("eggs",1.4)],
 m06=[P(137,(1,1.1),(.5,.45)),P(143,(1,1.1),(.5,.5),1.6),P(50,(1,1.1),(.5,.45),3)],
 m07=[P(145,(1.2,1.35),(.4,.5),ov=im("子育てを丸投げ",size=215),**B)],
 m08=[G("flow",top="カッコウの産卵",items=[["巣に\n入る"],["卵を1個\n取り除く","#F2B8A0"],["産んで\n逃げる"]],sub="産卵は早ければ10秒"),P(59,(1,1.1),(.45,.45),3.4)],
 m09=[P(173,(1,1.1),(.5,.25)),P(173,(1.4,1.55),(.5,.15),1.6,st("薄情",.4,.78,.25,160))],
 m10=[P(47,(1,1.1),(.4,.4)),P(87,(1,1.1),(.5,.45),2),P(39,(1,1.1),(.5,.25),4)],
 m11=[P(64,(1,1.1),(.4,.4)),P(64,(1.5,1.65),(.38,.28),1.3,st("悪質",.4,.78,.25,160))],
 m12=[P(2,(1,1.12),(.45,.42)),P(1,(1,1.12),(.45,.42),2),P(52,(1,1.12),(.5,.45),4)],
 m13=[P(137,(1.1,1.2),(.5,.4)),P(137,(1.5,1.65),(.5,.35),1.7,st("お礼なし",.4,.25,.25,130)),P(4,(1.1,1.25),(.55,.4),3.4)],
 m14=[G("evict"),P(17,(1.1,1.25),(.45,.4),4.6)],
 m15=[P(17,(1.3,1.5),(.45,.35),ov=im("ヒナが卵を捨てる",size=200),**B)],
 m15b=[P(141,(1,1.1),(.5,.4)),P(141,(1.4,1.55),(.45,.25),1.4,st("悪党",.4,.78,.25,190))],
 m16=[P(86,(1.2,1.35),(.45,.4)),P(143,(1.3,1.45),(.5,.45),1.8)],
 m17=[P(168,(1.3,1.45),(.55,.3)),P(38,(1.3,1.45),(.5,.4),1.3,st("置き逃げ",.5,.25,.78,130))],
 m18=[P(39,(1.2,1.35),(.5,.2)),G("num",2,top="自分で育てた数",n="ゼロ",sub="")],
 m19=[P(37,(1.3,1.45),(.65,.3)),G("eggs",1.5)],
 m20=[P(67,(1,1.1),(.45,.35)),P(53,(1.2,1.35),(.6,.5),1.8)],
 m21=[P(48,(1.3,1.45),(.72,.2),ov=im("カッコウです",size=230),**B)])
    sh=dict(
 s01=[P(17,(1.3,1.4),(.45,.35),ov=V("カッコウのヒナが","図々しすぎる",.68))],
 s02=[P(141,(1,1.1),(.5,.4)),P(17,(1.2,1.35),(.45,.35),1.6,tag("対象：カッコウのヒナ",.4,.2)),P(4,(1.1,1.25),(.52,.45),3)],
 s03=[P(1,(1,1.1),(.45,.45)),P(123,(1,1.1),(.42,.45),1.8)],
 s04=[P(52,(1.1,1.25),(.55,.4),ov=[im("1羽で",.6,190),im("大家族のふり",.7,180)],**BV)],
 s05=[G("beg")],
 s06=[P(0,(1,1.1),(.5,.3)),P(0,(1.5,1.65),(.5,.2),1.3,st("態度でか",.3,.5,.52,170))],
 s07=[P(2,(1,1.1),(.45,.45)),P(124,(1,1.1),(.65,.4),1.8)],
 s07b=[G("evict"),],
 s08=[P(53,(1.1,1.25),(.65,.5)),P(172,(1,1.1),(.5,.4),1.6)],
 s09=[P(67,(1,1.12),(.45,.35),ov=im("カッコウのヒナです",.66,160),**BV)])
    out("012_cuckoo",P,dict(subject="カッコウ",scientific="Cuculus canorus",title="カッコウの子育てが人任せすぎる",hook="他の鳥の巣に卵を産み、ヒナは目も開かないうちに残りの卵を捨てる"),dict(
 wiki=f("Common cuckoo","https://en.wikipedia.org/wiki/Common_cuckoo","Wikipedia",["全長は32〜34cm","ハイタカに似た胸のしま模様があり、相手の鳥を怖がらせて巣に近づきやすくする","卵を1個取り除いて自分の卵を産む"],"medium"),
 bto=f("Cuckoo Tracking Project","https://www.bto.org/get-involved/volunteer/projects/cuckoo-tracking","British Trust for Ornithology",["イギリスのカッコウは熱帯アフリカ(コンゴ盆地など)へ渡って冬を過ごす"]),
 behind=f("Female cuckoos might have the last laugh","https://communities.springernature.com/posts/female-cuckoos-might-have-the-last-laugh","Springer Nature Research Communities",["産卵は素早くひそかで、早ければ10秒ほどで終わる"]),
 country=f("Guide to cuckoos","https://www.countryfile.com/go-outdoors/the-secret-crimes-of-the-cuckoo/","BBC Countryfile Magazine",["メスは1シーズンに最大25個の卵を産む"]),
 cam=f("Birds evolve 'signature' patterns to distinguish cuckoo eggs from their own","https://www.cam.ac.uk/research/news/birds-evolve-signature-patterns-to-distinguish-cuckoo-eggs-from-their-own","University of Cambridge",["カッコウの卵は、狙う相手の卵の色や模様によく似ている"]),
 oumnh=f("Cuckoo","https://oumnh.ox.ac.uk/node/4964346","Oxford University Museum of Natural History",["他の鳥の巣の卵を1個取り除いて自分の卵を産む。子育ては全て相手の鳥に任せる","卵は相手の卵に似せてある"]),
 york=f("Female cuckoo calls misdirect host defences towards the wrong enemy (York & Davies)","https://www.nature.com/articles/s41559-017-0279-3.pdf","Nature Ecology & Evolution (2017)",["産卵後のメスの声はハイタカの声に似ていて、巣の持ち主の注意をそらし、卵が受け入れられやすくなる"]),
 adw=f("Cuculus canorus","https://animaldiversity.org/accounts/Cuculus_canorus","Animal Diversity Web",["ヒナは育ての親だけから世話とエサを受け、育ての親よりずっと大きくなる"]),
 natgeo=f("Brood parasites","https://www.nationalgeographic.com/animals/article/brood-parasites-mothers-day","National Geographic",["生まれてすぐ、目も見えないヒナが、他の卵を背中に乗せて巣の外へ押し出す"]),
 begging=f("Nestling cuckoos exploit hosts with begging calls that mimic a brood","https://pmc.ncbi.nlm.nih.gov/articles/PMC1689031","Proceedings of the Royal Society B (1998)",["カッコウのヒナ1羽の鳴き声は、ヒナ全員分の鳴き声に聞こえるほど速い。育ての親(ヨーロッパヨシキリ)は、それにつられてヒナ全員分と同じくらいのエサを運ぶ"])),main,sh,
 dict(titles=["カッコウの子育てが人任せすぎる","カッコウの親がろくでなしすぎる","カッコウのヒナが図々しすぎる","カッコウの産卵が早すぎる","カッコウの手口が悪質すぎる","カッコウの一家が悪党すぎる","カッコウの卵がそっくりすぎる","カッコウの悪知恵が働きすぎる","カッコウのヒナの初仕事がひどすぎる","カッコウの居候がひどすぎる"],shorts_title="カッコウのヒナが図々しすぎる #Shorts",hashtags=HT("カッコウ"),
  description="アフリカまで旅をして、10秒ほどで卵を産む多才な鳥、カッコウ。\nところが、子育ては全て他の鳥に押しつけます。\nヒナまで悪さをする、親子そろっての手口を解説しました。\n\n※渡りの話はイギリスのカッコウの調査です。産卵の時間と卵の数は、最も早い例と最大の値です。",
  shorts_description="他の鳥の巣で育つ、カッコウのヒナ。\n1羽なのに、ヒナ全員分に聞こえる速さで鳴いて、エサを運ばせます。\n\n※ヨーロッパヨシキリという鳥の巣で調べた研究です。"),
 [(48,(.7,.2),"子育て","放棄","ろくでなし"),(17,(.45,.4),"ヒナが","卵を捨てる","悪党"),(173,(.5,.2),"他人に","丸投げ","25個")])
