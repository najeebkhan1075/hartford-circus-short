# Hartford Circus Fire — Kaggle notebook cells (paste in order)

Composition `HartfordCircusShort`, **2097 frames exactly**, 69.913 s,
30 fps, 2K 1440x2560 (scale 1.3333). Repo:
`https://github.com/najeebkhan1075/hartford-circus-short.git` (public).

## Notebook settings (set BEFORE running any cell)
- **Accelerator: GPU T4 x2** (the session type proven for Halifax;
  rendering itself is **CPU / SwiftShader** — Chrome headless-shell
  with `--enable-unsafe-swiftshader`, `gl: "swangle"`. SwiftShader in
  the output is EXPECTED here; do not stop for it.)
- **Internet: ON** (clone + npm + Chrome download).
- **Persistence: "Variables and Files"** (so `/kaggle/working` frames
  and chunk mp4s survive a session restart; a restart resumes, it
  never re-renders a verified chunk).
- **NEVER use Save & Run All.** Run the cells interactively, in
  order, watching the output. If the session dies, reopen the same
  notebook (persistence restores the files), rerun Cells 1-4, then
  Cell 6 — verified chunks are skipped, only missing frames render.
- Free tier only. Never pay anything, never log in again.

## Cell 1 — check the box
```python
!nproc; free -g; df -h /kaggle/working | tail -1; node --version || echo "no node yet"
```

## Cell 2 — clone (idempotent; never deletes rendered frames)
```python
%%bash
set -e
if [ ! -d /kaggle/working/hartford-circus-short/.git ]; then
  git clone https://github.com/najeebkhan1075/hartford-circus-short.git /kaggle/working/hartford-circus-short
else
  echo "repo already present (persistence) — pulling latest, keeping out/"
  git -C /kaggle/working/hartford-circus-short pull
fi
ls /kaggle/working/hartford-circus-short
ls /kaggle/working/hartford-circus-short/audio /kaggle/working/hartford-circus-short/voice
```

## Cell 3 — system libs + Node + npm install (NOT npm ci) + Chrome
```python
%%bash
set -e
apt-get update -qq
apt-get install -y -qq libnss3 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 \
  libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 \
  libasound2t64 libpango-1.0-0 libcairo2 fonts-liberation ffmpeg
if ! command -v node >/dev/null || [ "$(node -e 'console.log(process.versions.node.split(".")[0])')" -lt 18 ]; then
  curl -fsSL https://deb.nodesource.com/setup_20.x | bash -
  apt-get install -y nodejs
fi
node --version; npm --version; ffmpeg -version | head -1
cd /kaggle/working/hartford-circus-short/remotion
npm install --no-audit --no-fund
npx remotion browser ensure
export CHROME_BIN=$(find "$PWD/node_modules/.remotion" -name chrome-headless-shell -type f | head -1)
echo "CHROME_BIN=$CHROME_BIN"
test -x "$CHROME_BIN"
"$CHROME_BIN" --version || true
```

## Cell 4 — bundle (from the remotion dir) + 5-frame smoke test
`render-frames.mjs` wraps `CHROME_BIN` with `--enable-unsafe-swiftshader`
itself (CPU render) and never re-renders a JPEG already on disk.
```python
%%bash
set -e
cd /kaggle/working/hartford-circus-short/remotion
export TEMP=$PWD/tmp/remotion-tmp TMP=$PWD/tmp/remotion-tmp REMOTION_TMP=$PWD/tmp/remotion-tmp
mkdir -p "$TEMP"
export CHROME_BIN=$(find "$PWD/node_modules/.remotion" -name chrome-headless-shell -type f | head -1)
BUNDLE=$(node scripts/bundle-only.mjs | sed 's/SERVE_URL=//')
echo "bundle: $BUNDLE"
echo "$BUNDLE" > /kaggle/working/hartford-bundle.txt
mkdir -p /kaggle/working/hartford-circus-short/out/hartford-circus/test5
SERVE_URL="$BUNDLE" node scripts/render-frames.mjs \
  /kaggle/working/hartford-circus-short/out/hartford-circus/test5 0-4 HartfordCircusShort
ls -lh /kaggle/working/hartford-circus-short/out/hartford-circus/test5/
python3 -c "from PIL import Image; im=Image.open('/kaggle/working/hartford-circus-short/out/hartford-circus/test5/element-0.jpeg'); print('frame0 size', im.size); assert im.size==(1440,2560)"
echo "SMOKE TEST OK — 5 frames at 1440x2560. Inspect one, then Cell 5."
```

## Cell 5 — render ALL 42 chunks x 50 frames (verified-skip resume)
2097 frames: c01=0-49 ... c41=2000-2049, c42=2050-2096 (47 frames).
A chunk is DONE only when its mp4 exists AND ffprobe counts exactly
the expected frames; anything else re-renders only its missing JPEGs.
This is the long cell. Do not Save & Run All; watch it here.
```python
%%bash
set -e
cd /kaggle/working/hartford-circus-short/remotion
export TEMP=$PWD/tmp/remotion-tmp TMP=$PWD/tmp/remotion-tmp REMOTION_TMP=$PWD/tmp/remotion-tmp
mkdir -p "$TEMP"
export CHROME_BIN=$(find "$PWD/node_modules/.remotion" -name chrome-headless-shell -type f | head -1)
BUNDLE=$(node scripts/bundle-only.mjs | sed 's/SERVE_URL=//')
echo "bundle: $BUNDLE"
ROOT=/kaggle/working/hartford-circus-short
mkdir -p "$ROOT/out/hartford-circus/frames" "$ROOT/out/hartford-circus/chunks"
TOTAL=2097; SIZE=50; NCHUNKS=42
frame_count() { ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames \
  -of default=noprint_wrappers=1:nokey=1 "$1" 2>/dev/null | tr -dc '0-9'; }
for i in $(seq 1 $NCHUNKS); do
  A=$(( (i-1)*SIZE )); B=$(( A+SIZE-1 )); [ $B -ge $TOTAL ] && B=$((TOTAL-1))
  CHUNK=$(printf "c%02d" $i)
  FDIR="$ROOT/out/hartford-circus/frames/$CHUNK"
  OUT="$ROOT/out/hartford-circus/chunks/${CHUNK}_f${A}-${B}.mp4"
  EXPECTED=$((B-A+1))
  if [ -f "$OUT" ] && [ "$(frame_count "$OUT")" = "$EXPECTED" ]; then
    echo "$(date -u +%FT%TZ) $CHUNK $A-$B SKIP (verified $EXPECTED frames)"; continue
  fi
  echo "$(date -u +%FT%TZ) $CHUNK $A-$B START (expect $EXPECTED)"
  mkdir -p "$FDIR"
  SERVE_URL="$BUNDLE" node scripts/render-frames.mjs "$FDIR" "$A-$B" HartfordCircusShort
  ls "$FDIR"/element-*.jpeg | sort -t- -k2 -n | awk '{print "file '\''" $0 "'\''"}' > /tmp/hartford_concat.txt
  ffmpeg -y -v error -f concat -safe 0 -i /tmp/hartford_concat.txt \
    -framerate 30 -c:v libx264 -crf 16 -pix_fmt yuv420p "$OUT"
  GOT=$(frame_count "$OUT")
  echo "$(date -u +%FT%TZ) $CHUNK $A-$B DONE frames=$GOT"
  [ "$GOT" = "$EXPECTED" ] || { echo "BAD COUNT $CHUNK got=$GOT want=$EXPECTED — rerun this cell, it resumes"; exit 1; }
done
echo "ALL 42 CHUNKS VERIFIED — 2097 frames"
ls -lh "$ROOT/out/hartford-circus/chunks/"
```

## Cell 6 — stitch + mux + verify EXACT frames
```python
%%bash
set -e
ROOT=/kaggle/working/hartford-circus-short
cd "$ROOT"
ls out/hartford-circus/chunks/*.mp4 | sort | awk '{print "file '\''" $0 "'\''"}' > /tmp/hartford_all.txt
wc -l /tmp/hartford_all.txt
ffmpeg -y -v error -f concat -safe 0 -i /tmp/hartford_all.txt -c copy out/hartford-circus/silent.mp4
ffmpeg -y -v error -i out/hartford-circus/silent.mp4 -i audio/mix.wav \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k out/hartford-circus/video.mp4
ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate \
  -of default=nw=1 out/hartford-circus/video.mp4
FRAMES=$(ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=nb_read_frames \
  -of default=noprint_wrappers=1:nokey=1 out/hartford-circus/video.mp4 | tr -dc '0-9')
echo "counted frames: $FRAMES (must be exactly 2097)"
[ "$FRAMES" = "2097" ] || { echo "FRAME COUNT MISMATCH"; exit 1; }
ffmpeg -v error -i out/hartford-circus/video.mp4 -vf blackdetect=d=0.5:pix_th=0.02 -f null - 2>&1 | head -20 || true
ls -lh out/hartford-circus/video.mp4
echo "FINAL OK: out/hartford-circus/video.mp4 — download from notebook Output/files."
```

## After download (parent agent)
Verify 2097 frames / 1440x2560 / 30 fps / ~69.9 s / AAC, spot-check
frames, then numbered delivery + Drive "3D 2k shorts" + title/hashtags
per standing rules. Next Kaggle story starts immediately after.
