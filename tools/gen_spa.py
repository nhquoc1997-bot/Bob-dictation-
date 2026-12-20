import json,subprocess,soundfile as sf,numpy as np,os
from kokoro_onnx import Kokoro
from spa import SPA
from chunks_lib import split
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
V=[("af_heart","en-us","US"),("bm_george","en-gb","UK"),("am_michael","en-us","US"),("bf_emma","en-gb","UK"),("af_bella","en-us","US"),("bm_lewis","en-gb","UK")]
Q={'US':[('am_adam','en-us'),('af_sarah','en-us'),('am_eric','en-us'),('af_nicole','en-us')],'UK':[('bm_daniel','en-gb'),('bf_isabella','en-gb'),('bm_fable','en-gb'),('bf_alice','en-gb')]}
R="/home/claude/bob-dictation-/";AU=R+"audio/";SPD=0.92
def enc(s,sr,out):sf.write("/tmp/s.wav",s,sr);subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/s.wav","-af","silenceremove=start_periods=1:start_threshold=-50dB,apad=pad_dur=0.15","-ac","1","-b:a","48k",out],check=True)
D=[x for x in json.load(open(R+"sentences.json")) if x["level"]!="SP"];qa=json.load(open(R+"qa.json"))
for i,(tp,en,vi,kind,qen,qvi) in enumerate(SPA):
  n=i+1;sid=f"sp-{n:03d}";v,lang,acc=V[n%6]
  if not os.path.exists(AU+sid+".mp3"):
    s,sr=k.create(en,voice=v,speed=SPD,lang=lang);enc(s,sr,AU+sid+".mp3")
  x=dict(id=sid,level="SP",topic=tp,en=en,vi=vi,accent=acc);ch=split(en)
  if len(en.split())>=8 and len(ch)>=2:
    segs=[];offs=[];t=0.0
    for c in ch:
      a,sr=k.create(c,voice=v,speed=SPD*0.92,lang=lang);nz=np.where(np.abs(a)>0.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1200] if len(nz) else a
      offs.append([round(t,2),round(t+len(a)/sr,2)]);segs+=[a,np.zeros(int(sr*0.6),dtype=a.dtype)];t+=len(a)/sr+0.6
    if not os.path.exists(AU+sid+"-c.mp3"):
      sf.write("/tmp/sc.wav",np.concatenate(segs),sr);subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/sc.wav","-ac","1","-b:a","48k",AU+sid+"-c.mp3"],check=True)
    x["ch"]=[{"t":c,"s":o[0],"e":o[1]} for c,o in zip(ch,offs)]
  D.append(x)
  lab='Câu hỏi' if qen.rstrip().endswith('?') else ('Câu đáp lại' if kind=='A' else 'Câu nói trước')
  qa[sid]=[lab,qen,qvi]
  if not os.path.exists(AU+sid+"-q.mp3"):
    qv,ql=Q[acc][n%4];s,sr=k.create(qen,voice=qv,speed=0.95,lang=ql);enc(s,sr,AU+sid+"-q.mp3")
  print(sid,flush=True)
json.dump(D,open(R+"sentences.json","w"),ensure_ascii=False,separators=(",",":"))
json.dump(qa,open(R+"qa.json","w"),ensure_ascii=False,separators=(",",":"))
print("DONE",len(D))
