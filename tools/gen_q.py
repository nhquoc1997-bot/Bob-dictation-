import json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
VOX={'US':[('am_adam','en-us'),('af_sarah','en-us'),('am_eric','en-us'),('af_nicole','en-us')],'UK':[('bm_daniel','en-gb'),('bf_isabella','en-gb'),('bm_fable','en-gb'),('bf_alice','en-gb')]}
D={x['id']:x for x in json.load(open('sentences.json'))};qa=json.load(open('qa.json'))
for n,(i,q) in enumerate(qa.items()):
  out=f'audio/{i}-q.mp3'
  if os.path.exists(out):continue
  v,l=VOX[D[i].get('accent','US')][n%4]
  s,sr=k.create(q[1],voice=v,speed=0.95,lang=l);sf.write('/tmp/q.wav',s,sr)
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/q.wav','-af','silenceremove=start_periods=1:start_threshold=-50dB,apad=pad_dur=0.15','-ac','1','-b:a','48k',out],check=True)
  print(i,flush=True)
print('DONE')
