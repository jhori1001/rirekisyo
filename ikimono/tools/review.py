import sys; sys.path.insert(0,'.')
from factory import llm; r=llm.review(sys.argv[1]); print(sum(r["scores"].values()),r["scores"]); print("FATAL",r["fatal"])
for k,v in r["reviews"].items(): print(k,"◯",v["good"],"✕",v["problems"])
