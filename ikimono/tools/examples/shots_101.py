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

HT=lambda *a:["#"+x for x in a]+["#動物","#生き物","#雑学","#進化ミスってる"]

P=K("hb")
def M(i,ss,name,at=None,z=1,fo=(.5,.5),ov=None,v=False):  # 登録済みの映像+「映像：○○」の札
    t="映像："+name; W=1080 if v else 1920
    return dict(kind="video",asset=f"gv_{i}",ss=ss,zoom=[z,round(z*1.04,3)],focus=list(fo),overlay=[dict(type="tag",text=t,size=40,x=round((.06 if v else .03)+(len(t)*40+44)/W/2,3),y=.185 if v else .075)]+([ov] if ov else []),**({} if at is None else dict(at=float(at))))
main=dict(
 m01=[P(22,(1.15,1.2),(.6,.3),ov=T("ハチドリの燃費が","悪すぎる",200,(.68,.86)))],
 m02=[P(32,(1,1.1),(.5,.4)),P(4,(1.2,1.3),(.55,.4),1.3,tag("対象：ハチドリ")),G("num",2.6,top="いちばん小さい種類の体長",n="約5センチ",sub="世界最小の鳥")],
 m03=[P(60,(1,1.1),(.5,.5)),P(33,(1.1,1.2),(.5,.4),2.0),P(58,(1,1.12),(.5,.45),3.6)],
 m04=[P(25,(1,1.1),(.4,.35)),G("num",1.3,top="心臓の動き(多い時)",n="1分1200回",sub="")],
 m05=[P(11,(1,1.1),(.5,.4)),P(36,(1.1,1.2),(.6,.5),1.5)],
 m06=[P(105,(1,1.1),(.5,.4)),P(81,(1,1.1),(.4,.25),2.0)],
 m07=[P(23,(1.1,1.25),(.5,.3),ov=im("1日に体重の8割飲む",size=175),**B)],
 m08=[P(52,(1,1.12),(.65,.55)),G("vs",1.9,a="体重",an="60kg",b="1日の量",bn="48kg",sub="人間に置きかえると(計算)")],
 m12=[M(215533,4,"カバ",None,1.1,(.6,.6)),M(216240,11,"カバ",2.2,1.4,(.45,.55))],
 m09=[G("vs",a="カバ",an="1.5%",b="ハチドリ",bn="80%",sub="体重に対する1日の量(約・蜜は水分込み)"),P(98,(1.2,1.35),(.65,.45),2.6),P(101,(1,1.1),(.5,.25),4.1,st("異常",.4,.84,.28,150))],
 m10=[P(11,(1.2,1.35),(.45,.35)),G("num",1.4,top="1日に回る花の数",n="1000〜2000",sub="")],
 m11=[P(67,(1,1.1),(.5,.35)),G("flow",1.5,top="ハチドリの悩み",items=[["食べる"],["飛ぶ","#F2B8A0"],["腹が\n減る"]],sub="そしてまた食べる")],
 m13=[P(110,(1,1.08),(.5,.18)),P(5,(1,1.1),(.62,.4),1.7)],
 m14=[P(117,(1,1.1),(.5,.3)),G("vs",1.6,a="活動中(最大)",an="1200",b="休眠中",bn="50",sub="1分間の心拍数(目安)"),P(137,(1,1.1),(.5,.3),4.6,st("情けない",.5,.2,.25,130))],
 m14b=[P(136,(1,1.1),(.45,.35)),P(93,(1,1.1),(.5,.4),2.0),P(22,(1,1.1),(.6,.35),3.8)],
 m15=[P(47,(1,1.12),(.45,.35),ov=im("休眠中の体温、3度",size=195),**B)],
 m15b=[P(103,(1,1.1),(.5,.3)),P(103,(1.4,1.55),(.5,.18),2.0,st("冷蔵庫並み",.4,.2,.25,115))],
 m16=[P(24,(1,1.1),(.35,.35)),P(47,(1.3,1.45),(.5,.25),1.9,st("見かけ倒し",.4,.24,.25,125))],
 m17=[P(58,(1.2,1.35),(.6,.35)),P(11,(1.3,1.45),(.45,.35),1.8,st("また飯",.5,.78,.25,150))],
 m18=[P(52,(1.2,1.35),(.7,.55)),P(25,(1.3,1.45),(.35,.25),1.6,st("無自覚",.4,.8,.25,150))],
 m19=[P(4,(1.3,1.45),(.55,.35)),M(215533,16,"カバ",1.9,1.05,(.6,.5))],
 m20=[P(36,(1.2,1.35),(.65,.5)),P(78,(1,1.1),(.5,.25),2.0)],
 m21=[P(17,(1.05,1.15),(.5,.25),ov=im("ハチドリです",size=230),**B)])
sh=dict(
 s01=[P(20,(1.05,1.12),(.5,.25),ov=V("ハチドリのケンカが","激しすぎる",.64))],
 s02=[P(79,(1,1.1),(.5,.3)),P(136,(1,1.1),(.42,.35),1.5,tag("対象：ハチドリ",.27,.2)),G("num",3.2,top="最小の種類のオスの体重",n="2g未満",sub="")],
 s03=[P(101,(1,1.1),(.5,.3)),P(22,(1,1.1),(.66,.3),2.0)],
 s04=[P(23,(1.05,1.18),(.46,.3),ov=[im("くちばしで",.62,170),im("のどを刺す",.72,180)],**BV)],
 s05=[G("duel")],
 s06=[P(11,(1,1.1),(.42,.35)),P(24,(1,1.1),(.3,.3),1.6,st("凶器",.4,.5,.52,190))],
 s07=[dict(kind="video",asset="gv_80161",ss=2,zoom=[1,1.04],focus=[.3,.5],overlay=[dict(type="tag",text="映像：タカの仲間",size=40,x=.229,y=.185)]),P(29,(1,1.12),(.32,.55),1.6),P(0,(1,1.1),(.5,.35),2.9)],
 s07b=[P(29,(2.0,2.3),(.72,.28)),P(78,(1,1.1),(.5,.25),1.6)],
 s08=[P(4,(1,1.1),(.55,.4)),M(80161,8,"タカの仲間",1.7,1,(.3,.5),None,True),P(93,(1,1.1),(.45,.4),3.1)],
 s09=[P(20,(1.05,1.18),(.5,.25),ov=im("ハチドリです",.66,160),**BV)])
out("101_trochilidae",P,dict(subject="ハチドリ",scientific="Trochilidae",title="ハチドリの燃費が悪すぎる",hook="蜜を体重の約8割も吸い、食べられない夜は体を冷やして耐える"),dict(
 bee=f("Facts about hummingbirds","https://www.discoverwildlife.com/plant-facts/animal-facts/birds/facts-about-hummingbirds","BBC Wildlife / Discover Wildlife",["最小のマメハチドリは鳥類で最小。オスの体長は5cm強、体重は2g未満"]),
 wing=f("Four reasons why there is more to hummingbirds than meets the eye","https://www.smithsonianmag.com/blogs/national-museum-of-natural-history/2022/09/02/four-reasons-why-there-is-more-to-hummingbirds-than-meets-the-eye/","Smithsonian National Museum of Natural History (2022)",["ノドアカハチドリは1秒に約53回羽ばたく"]),
 back=f("How the hummingbird evolved remarkable flying abilities","https://www.sciencefocus.com/nature/how-the-hummingbird-evolved-the-animal-kingdoms-most-remarkable-flying-abilities","BBC Science Focus",["空中で止まる飛び方と、後ろ向きの飛び方ができる"]),
 heart=f("Hummingbird torpor and heart rate","https://www.snexplores.org/article/hummingbirds-black-metaltail-survives-cold-torpor","Science News Explores",["心拍は活動中に多くて毎分約1200回。夜の休眠中は毎分50回前後(40〜80回と資料により差)まで下がる"]),
 memory=f("Hummingbirds can clock flower refills","https://www.sciencenews.org/article/hummingbirds-can-clock-flower-refills","Science News / Current Biology (2006)",["野生のアカフトオハチドリは、花の場所と、最後にいつ訪れたかを覚え、蜜が戻る時期に合わせて再訪した"]),
 diet=f("Uncovering the secrets behind hummingbirds' extreme lifestyle","https://www.smithsonianmag.com/science-nature/uncovering-the-secrets-behind-hummingbirds-extreme-lifestyle-180985186/","Smithsonian Magazine",["高い代謝をまかなうため、1日に体重の約80%の蜜を吸う(体重以上とする資料もある)","体重60kgに当てはめると60×0.8=48kg"]),
 flowers=f("How to create a hummingbird-friendly yard","https://www.audubon.org/hummingbird-friendly-yards","National Audubon Society",["1日に1000〜2000の花を訪れる必要がある","10〜15分ごとに食べる"]),
 hippo=f("Hippopotamus fact sheet: diet","https://ielc.libguides.com/sdzg/factsheets/hippopotamus/diet","San Diego Zoo Wildlife Alliance",["カバが1日に食べる量は体重の約1〜1.5%(25〜40kg)。PBSの資料も同じ割合を示す"]),
 torpor=f("This hummingbird survives cold nights by nearly freezing itself solid","https://www.sciencenews.org/article/hummingbirds-black-metaltail-cold-torpor","Science News / Biology Letters (2020)",["ペルーのアンデスのハチドリ6種26羽の調査。クロオハチドリの仲間で体温3.26度を記録。夜の体温を下げてエネルギーを節約する","昼間に十分なエネルギーを蓄えられないことが多く、夜を越すために休眠が欠かせない"]),
 cornell=f("The coolest hummingbird, as measured by an actual thermometer","https://www.allaboutbirds.org/news/?p=46446","Cornell Lab of Ornithology",["アンデスのハチドリで約3.3度の体温が測られた"]),
 bill=f("Feisty hummingbirds prioritize fencing over feeding","https://news.berkeley.edu/2019/01/02/feisty-hummingbirds-prioritize-fencing-over-feeding","UC Berkeley (2019)",["硬くとがったくちばしは相手を突くのに向く。武器になったくちばしは蜜を吸う効率が落ちる可能性がある","タカやフクロウなど、脅威とみなした鳥も攻撃することが知られる"]),
 throat=f("The evolution of an angry bird","https://today.uconn.edu/2014/11/the-evolution-of-an-angry-bird/","University of Connecticut (2014)",["オナガユミハチドリのオスは、くちばしで相手ののどを刺して争う。長くとがったくちばしのオスほど勝ちやすい"])),main,sh,
 dict(titles=["ハチドリの燃費が悪すぎる","ハチドリの食欲が異常すぎる","ハチドリの休眠が深すぎる","ハチドリの夜が寒すぎる","ハチドリが大食いすぎる","ハチドリの心臓が働きすぎる","ハチドリの暮らしが効率悪すぎる","ハチドリの腹が減りすぎる","ハチドリのケンカが激しすぎる","ハチドリの寝方が極端すぎる"],shorts_title="ハチドリのケンカが激しすぎる #Shorts",hashtags=HT("ハチドリ"),
  description="空中で止まり、後ろ向きにも飛べる高性能な鳥、ハチドリ。\nところが燃料の減り方がひどく、毎日、体重の約8割もの蜜を飲むと言われています。\nカバと比べても、体重のわりにはけた違いの大食いです。\nせっかくの性能が台無しになっている暮らしぶりを解説しました。\n\n※ハチドリには多くの種類がいて、数字は種類によって違います。花を訪れた時期を覚える話はアカフトオハチドリの研究、体温約3度は、ペルーのアンデス山脈にすむ種類が休眠していた時の記録です。",
  shorts_description="小さくてかわいいのに、くちばしで相手ののどを刺して戦うハチドリ。\nタカやフクロウにまで向かっていきます。\n\n※のどを刺すのは、オナガユミハチドリという種類のオスで観察された行動です。"),
 [(22,(.6,.3),"燃費が","最悪","腹ペコ"),(17,(.5,.3),"心臓","1200回","毎分"),(24,(.35,.35),"体温","3度","休眠中")])
