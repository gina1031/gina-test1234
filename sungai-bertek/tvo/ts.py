import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
for f in sys.argv[1:]:
    pcm = subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    segs,_ = m.transcribe(np.frombuffer(pcm,np.int16).astype(np.float32)/32768, language="en", beam_size=5, word_timestamps=True)
    ws=[w for s in segs for w in s.words]
    print(f, " ".join(f"{w.word.strip()}@{w.start:.2f}-{w.end:.2f}" for w in ws[-12:]))
