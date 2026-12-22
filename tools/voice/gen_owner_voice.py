"""Owner-voice TTS (Chatterbox voice clone of the channel owner's OWN recording, made with consent 2026-12-21).
Same interface as Kokoro gen.py:
  python gen_owner_voice.py <ref_wav> <tempo> <out_dir> <config.json>
writes <out_dir>/seg{i}.wav for config["lines"] and prints the durations.
Each line is generated up to 3 times; a Whisper transcript picks the take that matches the script best.
<tempo> speeds the finished audio up without changing pitch (1.0 = natural pace).
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, torch, torchaudio as ta, librosa
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel

ref, tempo, out_dir, cfg = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
lines = json.load(open(cfg))["lines"]
m = ChatterboxTTS.from_pretrained(device="cpu")
m.prepare_conditionals(ref, exaggeration=0.55)
asr = WhisperModel("base.en", device="cpu", compute_type="int8")

def words(t):
    return [w for w in re.sub(r"[^a-z ]", " ", t.lower()).split() if w]

def score(line, wav):
    a = librosa.load(wav, sr=16000)[0]
    heard = words(" ".join(s.text for s in asr.transcribe(a, initial_prompt="Excel Nova, Excel, Word, PowerPoint")[0]))
    want = [w for w in words(line) if not re.search(r"thousand|hundred|percent|one|two|three|four|five|six|seven|eight|nine|ten|twenty|fifty", w)]
    if not want: return 1.0
    # in-order coverage: first and last words matter most (catches clipped starts/ends)
    hit = sum(w in heard for w in want) / len(want)
    ends = (want[0] in heard[:3]) + (want[-1] in heard[-4:])
    return hit + 0.25 * ends

af = ("silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.04,areverse,"
      "silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.06,areverse,"
      f"atempo={tempo},loudnorm=I=-16:TP=-1.5")
d = []
for i, l in enumerate(lines):
    best = None
    for take in range(3):
        torch.manual_seed(7 + 101 * take)
        w = m.generate(l, exaggeration=0.55, cfg_weight=0.45, temperature=0.7)
        raw = os.path.join(tempfile.gettempdir(), f"ownervoice_{i}_{take}.wav")
        ta.save(raw, w, m.sr)
        s = score(l, raw)
        if best is None or s > best[0]: best = (s, raw)
        if s >= 1.5: break
    out = os.path.join(out_dir, f"seg{i}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", best[1], "-af", af, "-ar", "24000", "-ac", "1", out], check=True)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
    d.append(round(dur, 2)); print(f"line {i}: score {best[0]:.2f} take {take+1}", file=sys.stderr)
# fit: Shorts are 30 s; keep the narration at most MAX_TOTAL s so make_short/make_howto have room for pauses
MAX_TOTAL = float(os.environ.get("OWNER_VOICE_MAX", "27"))
if sum(d) > MAX_TOTAL:
    f = sum(d) / MAX_TOTAL
    for i in range(len(d)):
        p_ = os.path.join(out_dir, f"seg{i}.wav"); tmp = p_ + ".fit.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p_, "-af", f"atempo={f:.4f}", tmp], check=True); os.replace(tmp, p_)
        d[i] = round(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p_])), 2)
    print(f"fitted x{f:.3f}", file=sys.stderr)
print(json.dumps(d), round(sum(d), 2))
