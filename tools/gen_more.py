import json,os,subprocess,sys,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
from more import M
from chunks_lib import split
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
V=[("af_heart","en-us","US"),("bm_george","en-gb","UK"),("am_michael","en-us","US"),("bf_emma","en-gb","UK"),("af_bella","en-us","US"),("bm_lewis","en-gb","UK")]
SP={"A1":0.85,"A2":0.9,"B1":0.95,"B2":1.0,"T7":1.0,"LT":0.92,"PV":0.92}
ROOT="/home/claude/bob-dictation-/"; AU=ROOT+"audio/"
def enc(s,sr,out): sf.write("/tmp/x.wav",s,sr); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/x.wav","-af","silenceremove=start_periods=1:start_threshold=-50dB,apad=pad_dur=0.15","-ac","1","-b:a","48k",out],check=True)
D=json.load(open(ROOT+"sentences.json")); have={x["id"] for x in D}
new=[]
for lv,rows in M.items():
  for i,(tp,en,vi) in enumerate(rows):
    n=51+i; sid=f"{lv.lower()}-{n:03d}"; v,lang,acc=V[(n)%len(V)]
    if sid in have: continue
    s,sr=k.create(en,voice=v,speed=SP[lv],lang=lang); enc(s,sr,AU+sid+".mp3")
    x=dict(id=sid,level=lv,topic=tp,en=en,vi=vi,accent=acc)
    ch=split(en)
    if len(en.split())>=8 and len(ch)>=2:
      segs=[];offs=[];t=0.0
      for c in ch:
        a,sr=k.create(c,voice=v,speed=SP[lv]*0.92,lang=lang)
        nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+1200] if len(nz) else a
        offs.append([round(t,2),round(t+len(a)/sr,2)]); segs+=[a,np.zeros(int(sr*0.6),dtype=a.dtype)]; t+=len(a)/sr+0.6
      sf.write("/tmp/c.wav",np.concatenate(segs),sr)
      subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/c.wav","-ac","1","-b:a","48k",AU+sid+"-c.mp3"],check=True)
      x["ch"]=[{"t":c,"s":o[0],"e":o[1]} for c,o in zip(ch,offs)]
    new.append(x); print(sid,flush=True)
order=["A1","A2","B1","B2","T7","LT","PV"]
D=sorted(D+new,key=lambda x:(order.index(x["level"]),x["id"]))
json.dump(D,open(ROOT+"sentences.json","w"),ensure_ascii=False,separators=(",",":"))
from collections import Counter; print("DONE",len(D),Counter(x["level"] for x in D))
