import json,os,subprocess,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
from hospitality import LT,PV
from chunks_lib import split
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
V=[("af_heart","en-us","US"),("bm_george","en-gb","UK"),("am_michael","en-us","US"),("bf_emma","en-gb","UK"),("af_bella","en-us","US"),("bm_lewis","en-gb","UK")]
D=json.load(open("/home/claude/bob-dictation-/sentences.json")); D=[x for x in D if x["level"] not in("LT","PV")]
def enc(s,sr,out): sf.write("/tmp/x.wav",s,sr); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/x.wav","-af","silenceremove=start_periods=1:start_threshold=-50dB,apad=pad_dur=0.15","-ac","1","-b:a","48k",out],check=True)
out="/home/claude/bob-dictation-/audio/"
for lv,rows in (("LT",LT),("PV",PV)):
  for i,(tp,en,vi) in enumerate(rows):
    sid=f"{lv.lower()}-{i+1:03d}"; v,lang,acc=V[i%len(V)]
    if not os.path.exists(out+sid+".mp3"):
      s,sr=k.create(en,voice=v,speed=0.92,lang=lang); enc(s,sr,out+sid+".mp3")
    x=dict(id=sid,level=lv,topic=tp,en=en,vi=vi,accent=acc)
    ch=split(en)
    side=f"/home/claude/dict/side/{sid}.json"
    if len(en.split())>=8 and len(ch)>=2 and os.path.exists(side):
      x["ch"]=json.load(open(side))
    elif len(en.split())>=8 and len(ch)>=2:
      segs=[];offs=[];t=0.0
      for c in ch:
        a,sr=k.create(c,voice=v,speed=0.85,lang=lang)
        nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+1200] if len(nz) else a
        offs.append([round(t,2),round(t+len(a)/sr,2)]); segs+=[a,np.zeros(int(sr*0.6),dtype=a.dtype)]; t+=len(a)/sr+0.6
      sf.write("/tmp/c.wav",np.concatenate(segs),sr)
      subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/c.wav","-ac","1","-b:a","48k",out+sid+"-c.mp3"],check=True)
      x["ch"]=[{"t":c,"s":o[0],"e":o[1]} for c,o in zip(ch,offs)]; json.dump(x["ch"],open(side,"w"))
    D.append(x)
json.dump(D,open("/home/claude/bob-dictation-/sentences.json","w"),ensure_ascii=False,separators=(",",":"))
from collections import Counter; print(len(D),Counter(x["level"] for x in D))
