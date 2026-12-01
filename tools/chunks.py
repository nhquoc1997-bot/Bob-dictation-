import json,re,subprocess,os,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
D=json.load(open("site/sentences.json"))
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
VO={"US":["af_heart","am_michael","af_bella"],"UK":["bm_george","bf_emma"]}
SP={"A1":0.85,"A2":0.9,"B1":0.95,"B2":1.0}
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
# voice used per sentence: reproduce gen.py order
V=["af_heart","bm_george","am_michael","bf_emma","af_bella"];L={"af":"en-us","am":"en-us","bf":"en-gb","bm":"en-gb"}
n=0
for i,x in enumerate(D):
    ch=split(x["en"])
    if len(x["en"].split())<8 or len(ch)<2: x.pop("ch",None); continue
    v=V[i%5]; segs=[];offs=[];t=0.0
    for c in ch:
        s,sr=k.create(c,voice=v,speed=SP[x["level"]]*0.92,lang=L[v[:2]])
        nz=np.where(np.abs(s)>0.01)[0]; s=s[max(0,nz[0]-600):nz[-1]+1200] if len(nz) else s
        offs.append([round(t,2),round(t+len(s)/sr,2)]); segs.append(s); gap=np.zeros(int(sr*0.6),dtype=s.dtype); segs.append(gap); t+=len(s)/sr+0.6
    sf.write("/tmp/c.wav",np.concatenate(segs),sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/c.wav","-ac","1","-b:a","48k",f"site/audio/{x['id']}-c.mp3"],check=True)
    x["ch"]=[{"t":c,"s":o[0],"e":o[1]} for c,o in zip(ch,offs)]; n+=1
json.dump(D,open("site/sentences.json","w"),ensure_ascii=False,separators=(",",":"))
print(n); print([c["t"] for c in D[-3]["ch"]]); print([c["t"] for c in D[150]["ch"]])
