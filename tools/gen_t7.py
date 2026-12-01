import json,subprocess,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
from toeic import T
from chunks_lib import split
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
V=[("am_michael","en-us","US"),("bf_emma","en-gb","UK"),("af_heart","en-us","US"),("bm_george","en-gb","UK"),("af_bella","en-us","US"),("bm_lewis","en-gb","UK")]
D=json.load(open("site/sentences.json")); D=[x for x in D if x["level"]!="T7"]
def enc(s,sr,out): sf.write("/tmp/x.wav",s,sr); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/x.wav","-af","silenceremove=start_periods=1:start_threshold=-50dB,apad=pad_dur=0.15","-ac","1","-b:a","48k",out],check=True)
for i,(tp,en,vi) in enumerate(T):
    sid=f"t7-{i+1:03d}"; v,lang,acc=V[i%len(V)]
    s,sr=k.create(en,voice=v,speed=1.0,lang=lang); enc(s,sr,f"site/audio/{sid}.mp3")
    ch=split(en); segs=[];offs=[];t=0.0
    for c in ch:
        a,sr=k.create(c,voice=v,speed=0.92,lang=lang)
        nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+1200] if len(nz) else a
        offs.append([round(t,2),round(t+len(a)/sr,2)]); segs+= [a,np.zeros(int(sr*0.6),dtype=a.dtype)]; t+=len(a)/sr+0.6
    sf.write("/tmp/c.wav",np.concatenate(segs),sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/c.wav","-ac","1","-b:a","48k",f"site/audio/{sid}-c.mp3"],check=True)
    D.append(dict(id=sid,level="T7",topic=tp,en=en,vi=vi,accent=acc,ch=[{"t":c,"s":o[0],"e":o[1]} for c,o in zip(ch,offs)]))
json.dump(D,open("site/sentences.json","w"),ensure_ascii=False,separators=(",",":"))
print(len(D)); print([c["t"] for c in D[-1]["ch"]]); print(max(len(x["ch"]) for x in D if x["level"]=="T7"))
