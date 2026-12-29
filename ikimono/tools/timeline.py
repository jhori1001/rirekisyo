import sys; sys.path.insert(0,'.')
from factory import render
import collections
q=sys.argv[1]
for k in("main","shorts"):
    L,t=render.timeline(q,k); print("##",q,k,round(t,1))
    try: Z=render.shots(q,k,L,t)
    except Exception as e: print("ERR",repr(e)); Z=[]
    D=collections.defaultdict(list)
    for s in Z: D[s["line"]].append(round(s["n"]/30,1))
    print({l:v for l,v in D.items() if any(x>4.6 or x<.9 for x in v)})
    print(" ".join(l["id"]+":"+l["kana"].replace("_","").replace("/","").replace("'","") for l in L))
