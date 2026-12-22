import sys, re, difflib, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
tgt=open(sys.argv[1]).read()
def norm(s):
    s=s.lower(); s=re.sub(r"[^a-z0-9 ]"," ",s); return " ".join(s.split())
for f in sys.argv[2:]:
    pcm=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    a=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
    res=[]
    for s in range(0,max(1,len(a)-16000*10),16000*10):
        _,info=m.transcribe(a[s:s+16000*30],beam_size=1,without_timestamps=True)
        p=dict(info.all_language_probs); res.append((p.get('ms',0),p.get('th',0),p.get('en',0)))
    r=np.array(res).mean(0); worst_th=max(x[1] for x in res)
    segs,_=m.transcribe(a,language="ms",beam_size=5); txt=" ".join(s.text for s in segs)
    sc=difflib.SequenceMatcher(None,norm(txt),norm(tgt)).ratio()
    print(f"{f} dur {len(a)/16000:.1f} ms {r[0]:.2f} th {r[1]:.2f} (max {worst_th:.2f}) en {r[2]:.2f} score {sc:.3f} | {txt}",flush=True)
