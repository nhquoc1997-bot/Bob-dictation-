import re
BRK={"and","but","because","when","if","to","for","that","before","after","so","while","until","as","than","by","with","about","who","which","what","whatever","no","or"}
def split(s):
    parts=[p.strip() for p in re.split(r'(?<=[,.?!])\s+',s) if p.strip()]
    out=[]
    for p in parts:
        w=p.split()
        while len(w)>7:
            best=None
            for i in range(3,len(w)-2):
                if w[i].lower().strip(",.") in BRK:
                    if best is None or abs(i-len(w)/2)<abs(best-len(w)/2): best=i
            if best is None: best=len(w)//2
            out.append(" ".join(w[:best])); w=w[best:]
        out.append(" ".join(w))
    # merge tiny pieces
    m=[]
    for p in out:
        if m and (len(p.split())<=2 or len(m[-1].split())<=2): m[-1]+=" "+p
        else: m.append(p)
    return m
