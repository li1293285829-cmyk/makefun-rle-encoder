import os
from itertools import groupby
try:
    name=os.listdir("/input")[0]
    with open("/input/"+name,"rb") as f:
        d=f.read().strip()
    out=[];ap=out.append
    for k,g in groupby(d):
        ap(chr(k));ap(str(len(list(g))))
    with open("/output/"+name[:-3]+".out","w") as f:
        f.write("".join(out)+"\n")
except Exception:
    import sys
    d=sys.stdin.buffer.read().strip()
    out=[];ap=out.append
    for k,g in groupby(d):
        ap(chr(k));ap(str(len(list(g))))
    sys.stdout.write("".join(out)+"\n")
