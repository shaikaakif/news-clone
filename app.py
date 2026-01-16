from TTS.api import TTS
from pathlib import Path

SCRIPT_PATH = Path("scripts/today.txt")
SPEAKER_WAV = Path("voice/urdu_anchor_reference.wav")
OUT_PATH = Path("output/urdu_news.wav")

text = SCRIPT_PATH.read_text(encoding="utf-8")

# Remove hashtag lines and empty extra spaces
clean_lines = []
for line in text.splitlines():
    line = line.strip()
    if not line:
        clean_lines.append("")
        continue
    if line.startswith("#"):
        continue
    if "ہیش ٹیگز" in line:
        continue
    if "اگر آپ چاہیں" in line:
        continue
    clean_lines.append(line)

urdu_script = "\n".join(clean_lines).strip()

tts = TTS(
    model_name="tts_models/multilingual/multi-dataset/xtts_v2",
    gpu=False
)

tts.tts_to_file(
    text=urdu_script,
    speaker_wav=str(SPEAKER_WAV),
    language="ur",
    file_path=str(OUT_PATH),
    split_sentences=True
)

print("Generated:", OUT_PATH)
