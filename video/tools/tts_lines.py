"""Generate one voiceover clip per script line with Kokoro TTS (voice: bm_george).

Setup (once per session):
  pip install kokoro-onnx soundfile
  mkdir -p ~/kokoro-models && cd ~/kokoro-models
  curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
  curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

Run from video/:  python3 tools/tts_lines.py
Writes audio/vo1.wav … vo7.wav and prints each clip's length. If a length changes,
update VO_T in audio.py and the timings in index.html (see CLAUDE.md).
"""
import json
import os

import soundfile as sf
from kokoro_onnx import Kokoro

M = os.environ.get("KOKORO_DIR", os.path.expanduser("~/kokoro-models"))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audio")
VOICE = os.environ.get("VOICE", "bm_george")

LINES = [
    "Visiting another office next week? Why dig through emails and fill in forms, just to plan it?",
    "Now, just ask Claude.",
    "Claude checks your Outlook, and finds your flight to Mumbai.",
    "You land Monday evening, so it plans your office days, Tuesday to Thursday.",
    "Then it fills in your Workplace Service Delivery request in ServiceNow, and submits it.",
    "One message. Your visit, booked.",
    "RenaissanceRe. Workplace, powered by Claude and ServiceNow.",
]

k = Kokoro(os.path.join(M, "kokoro-v1.0.onnx"), os.path.join(M, "voices-v1.0.bin"))
lengths = []
for i, line in enumerate(LINES):
    audio, sr = k.create(line, voice=VOICE, speed=1.0, lang="en-us")
    sf.write(os.path.join(OUT, f"vo{i + 1}.wav"), audio, sr)
    lengths.append(round(len(audio) / sr, 2))
print(json.dumps(lengths))
