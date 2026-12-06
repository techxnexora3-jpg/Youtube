import soundfile as sf, sys, json
from kokoro_onnx import Kokoro
k = Kokoro(sys.argv[1]+"/kokoro-v1.0.onnx", sys.argv[1]+"/voices-v1.0.bin")
import json
lines = json.load(open(sys.argv[5]))["lines"]
voice, speed = sys.argv[2], float(sys.argv[3])
d=[]
for i,l in enumerate(lines):
    a, sr = k.create(l, voice=voice, speed=speed, lang="en-us")
    sf.write(f"{sys.argv[4]}/seg{i}.wav", a, sr); d.append(round(len(a)/sr,2))
print(json.dumps(d), sum(d))
