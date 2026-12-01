import json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
from sentences import S
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
V=[("af_heart","en-us","US"),("bm_george","en-gb","UK"),("am_michael","en-us","US"),("bf_emma","en-gb","UK"),("af_bella","en-us","US")]
SP={"A1":0.85,"A2":0.9,"B1":0.95,"B2":1.0}
os.makedirs("site/audio",exist_ok=True)
out=[];cnt={}
for i,(lv,tp,en,vi) in enumerate(S):
    cnt[lv]=cnt.get(lv,0)+1; sid=f"{lv.lower()}-{cnt[lv]:03d}"
    v,lang,acc=V[i%len(V)]
    mp3=f"site/audio/{sid}.mp3"
    if not os.path.exists(mp3):
        s,sr=k.create(en,voice=v,speed=SP[lv],lang=lang)
        sf.write("/tmp/x.wav",s,sr)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/x.wav","-af","silenceremove=start_periods=1:start_threshold=-50dB,apad=pad_dur=0.15","-ac","1","-b:a","48k",mp3],check=True)
    out.append(dict(id=sid,level=lv,topic=tp,en=en,vi=vi,accent=acc))
json.dump(out,open("site/sentences.json","w"),ensure_ascii=False,indent=0)
print(len(out))
