import re, budoux
from .common import CFG
P=budoux.load_default_japanese_parser(); C=CFG["colors"]
ass=lambda h:"&H00"+h[5:7]+h[3:5]+h[1:3]+"&"
strip=lambda s:re.sub(r"[*!]","",s).replace("|","")
clean=lambda s:re.sub(r"[、。](?=[*!]*$)","",s.replace("|",""))
def wrap(s,maxc):
    """最大2行。意味の切れ目(BudouX)で行長が最も揃う位置で折る"""
    b=strip(s)
    if len(b)<=maxc: return [s]
    acc=0; best=None
    for ph in P.parse(b)[:-1]:
        acc+=len(ph); d=max(acc,len(b)-acc)
        if best is None or d<best[0]: best=(d,acc)
    if best is None or best[0]>maxc: best=(0,len(b)//2)
    k=n=0
    for k,ch in enumerate(s):
        if n==best[1] and ch not in "*!": break
        if ch not in "*!": n+=1
    # 強調の途中で折る場合もタグは行をまたいで有効
    return [s[:k],s[k:]]
def color(s,k=112):
    o="";on=None
    for ch in s:
        if ch in "*!":
            if on: o+=r"{\c&HFFFFFF&\fscx100\fscy100}";on=None
            else: on=ch;o+=r"{\c%s\fscx%d\fscy%d}"%(ass(C["yellow" if ch=="*" else "red"]),k,k)
        else:o+=ch
    return o
def tc(t,srt=False):
    ms=max(0,round(t*1000)); h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}" if srt else f"{h}:{m:02}:{s:02}.{ms//10:02}"
def chunks(lines):
    o=[]
    for l in lines:
        cs=l["text"].split("/")
        for i,c in enumerate(cs):
            o.append((bool(l.get("hide_sub")), l["start"]+l["chunk_starts"][i], l["start"]+l["chunk_starts"][i+1] if i+1<len(cs) else min(l["end"]+.25,l["next"]), clean(c)))
    return o
def write(lines,W,H,assp,srtp):
    v=H>W; size,maxc,mv=(78,10,500) if v else (92,19,58)
    h=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: D,IkimonoGothic,{size*1.4:.0f},&H00FFFFFF,&H00FFFFFF,&H00100C0A,&H80000000,0,0,0,0,100,100,1,0,1,9,3,2,30,30,{mv},1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    srt=[]
    for i,(hide,a,b,s) in enumerate(chunks(lines),1):
        w=wrap(s,maxc)
        if not hide: h+=f"Dialogue: 0,{tc(a)},{tc(b)},D,,0,0,0,,{color(chr(10).join(w),106 if v else 112).replace(chr(10),chr(92)+'N')}\n"  # 特大テロップの行は焼き込まずSRTにだけ残す
        srt.append(f"{i}\n{tc(a,1)} --> {tc(b,1)}\n"+"\n".join(strip(x) for x in w)+"\n")
    assp.write_text(h); srtp.write_text("\n".join(srt))
