# Short-making tools

Setup (once per session):
```
pip install kokoro-onnx soundfile
mkdir -p ~/tts && cd ~/tts
curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```
Per video (copy a config in `configs/`, edit tips/lines/paths; total speech must be ≤ ~29 s):
```
python3 make_voice.py ~/tts am_michael 1.25 <vo_dir> <config.json>
python3 make_short.py <config.json>     # 30 s 1080x1920 MP4 with voice + music
python3 make_thumb_v.py <config.json>   # 1080x1920 vertical Shorts thumbnail (USE THIS)
python3 make_thumb.py <config.json>     # 1280x720 (only for long-form videos)
```
Then commit to `shorts/<date>-<topic>/` and upload via Zapier YouTube using the raw.githubusercontent.com link.
