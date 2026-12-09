import sys, re, difflib, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
tgt = open(__import__("os").environ["TGT"]).read()
n = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower())
for f in sys.argv[1:]:
    pcm = subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    txt = " ".join(s.text for s in m.transcribe(np.frombuffer(pcm,np.int16).astype(np.float32)/32768, language="en", beam_size=5)[0])
    t = n(txt); sc = difflib.SequenceMatcher(None, t, n(tgt)).ratio()
    print(f"{f} {sc:.3f} | {txt}", flush=True)
