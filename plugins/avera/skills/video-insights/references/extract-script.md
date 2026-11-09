# video-insights.sh

Downloads a video (or takes a local file) and writes metadata, a timestamped transcript, contact sheets and scene keyframes for analysis.

The plugin directory accepts only Markdown, text, JSON, YAML and images, so this script is stored here as a fenced block. Write it to a working file before running it:

```bash
sed -n '/^````bash$/,/^````$/{//!p}' ${CLAUDE_PLUGIN_ROOT}/skills/video-insights/references/extract-script.md > video-insights.sh
```

Edit the copy if a value needs changing; never edit this reference for a one-off run.

````bash
#!/usr/bin/env bash
# Download a video from a link (or take a local file), then extract what an
# agent needs to analyse it: metadata, a timestamped transcript, keyframes and
# contact sheets. Analysis and tips are written by the agent from these files.
#
# Usage: video-insights.sh <url-or-file> [output-dir]
# Env:   WHISPER_MODEL   whisper.cpp model name (default: base; e.g. small, medium, base.en)
#        WHISPER_LANG    language code or "auto" (default: auto)
#        SHEET_EVERY     seconds between contact-sheet frames (default: auto by length)
set -euo pipefail

src="${1:?usage: video-insights.sh <url-or-file> [output-dir]}"
out="${2:-./video-insights-$(date +%Y%m%d-%H%M%S)}"
model="${WHISPER_MODEL:-base}"
lang="${WHISPER_LANG:-auto}"
cache="${XDG_CACHE_HOME:-$HOME/.cache}/whisper-cpp"

need() { command -v "$1" >/dev/null 2>&1 || { echo "missing: $1 ($2)" >&2; exit 2; }; }
need ffmpeg "brew install ffmpeg | apt-get install ffmpeg"
need ffprobe "ships with ffmpeg"

mkdir -p "$out/frames"

# 1. Get the video -----------------------------------------------------------
if [[ -f "$src" ]]; then
  cp "$src" "$out/video.${src##*.}"
  video="$out/video.${src##*.}"
  printf '{"source":"file","path":%s}\n' "$(printf '%s' "$src" | python3 -c 'import json,sys;print(json.dumps(sys.stdin.read()))')" > "$out/meta.json"
else
  need yt-dlp "brew install yt-dlp | pipx install yt-dlp"
  if ! yt-dlp --no-playlist -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 \
        --write-info-json --no-write-comments -o "$out/video.%(ext)s" "$src" >"$out/download.log" 2>&1; then
    echo "download failed; see $out/download.log" >&2
    echo "hint: for a public Facebook reel, open it in a browser, read browser_native_hd_url from the page HTML, then rerun with: curl -L -o reel.mp4 '<url>' && bash video-insights.sh reel.mp4 $out" >&2
    exit 3
  fi
  video="$(ls "$out"/video.* | grep -v '\.json$' | head -1)"
  if [[ -f "$out/video.info.json" ]]; then
    python3 - "$out/video.info.json" "$out/meta.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
keep = ["title", "description", "uploader", "channel", "upload_date", "duration",
        "view_count", "like_count", "comment_count", "webpage_url", "extractor"]
json.dump({k: d.get(k) for k in keep if d.get(k) is not None}, open(sys.argv[2], "w"), indent=1)
PY
    rm -f "$out/video.info.json"
  fi
fi

dur="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video" | cut -d. -f1)"
dur="${dur:-0}"
has_audio="$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$video" | head -1)"

# 2. Visuals: scene-change keyframes + evenly spaced contact sheets ----------
ffmpeg -v error -i "$video" -vf "select='gt(scene,0.35)',scale=540:-2,format=yuvj420p" -fps_mode vfr -frames:v 40 "$out/frames/scene_%03d.jpg" || true
every="${SHEET_EVERY:-}"
if [[ -z "$every" ]]; then
  if (( dur <= 120 )); then every=3; elif (( dur <= 600 )); then every=10; elif (( dur <= 1800 )); then every=30; else every=60; fi
fi
ffmpeg -v error -i "$video" -vf "fps=1/${every},scale=360:-2,tile=6x2,format=yuvj420p" "$out/frames/sheet_%02d.jpg"

# 3. Audio transcript ---------------------------------------------------------
transcriber="none"
if [[ -n "$has_audio" ]]; then
  ffmpeg -v error -y -i "$video" -ar 16000 -ac 1 -c:a pcm_s16le "$out/audio.wav"
  if command -v whisper-cli >/dev/null 2>&1; then
    mfile="$cache/ggml-$model.bin"
    if [[ ! -f "$mfile" ]]; then
      mkdir -p "$cache"
      echo "downloading whisper model $model (one time)" >&2
      curl -fL --retry 3 -o "$mfile.part" "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-$model.bin"
      mv "$mfile.part" "$mfile"
    fi
    whisper-cli -m "$mfile" -l "$lang" -f "$out/audio.wav" -otxt -osrt -of "$out/transcript" >"$out/transcribe.log" 2>&1
    transcriber="whisper.cpp:$model"
  elif command -v whisper >/dev/null 2>&1; then
    whisper "$out/audio.wav" --model "$model" --output_format all --output_dir "$out" >"$out/transcribe.log" 2>&1
    mv "$out/audio.txt" "$out/transcript.txt"; mv "$out/audio.srt" "$out/transcript.srt"
    transcriber="openai-whisper:$model"
  else
    echo "no transcriber found (brew install whisper-cpp); continuing with visuals only" >&2
  fi
  rm -f "$out/audio.wav"
fi

python3 - "$out" "$dur" "$transcriber" <<'PY'
import json, os, sys
out, dur, tr = sys.argv[1], int(sys.argv[2]), sys.argv[3]
p = os.path.join(out, "meta.json")
m = json.load(open(p)) if os.path.exists(p) else {}
m.update({"duration_s": dur, "transcriber": tr,
          "frames": sorted(os.listdir(os.path.join(out, "frames")))})
json.dump(m, open(p, "w"), indent=1)
PY

echo "done: $out"
ls -1 "$out"
````
