# Build notes — Hartford Circus Fire 1944 (Queue-3 #3, Kaggle)
- Facts verified 2026-12-07 (Connecticut State Library, Smithsonian,
  Wikipedia, Hartford Courant editorial): 6 July 1944 Ringling Bros.
  matinee, Hartford; ~7,000 people; big top 450 ft, canvas waterproofed
  with paraffin wax dissolved in gasoline; small sidewall flame ~2:40pm,
  cause undetermined; fire raced roof, band kept playing, some exits
  blocked by animal chutes/equipment; 167 died, many children; Little
  Miss 1565 long unidentified (1991 ID disputed); flameproof tents,
  clear exits, fire crews/inspections followed.
- Sensitive memorial tone: no death jokes, no bodies, no trapped-crowd
  spectacle; fire distant on roof, families helped out, animals led
  out safely, memorial wreath + clear-exit callback.
- Script 231 words / 18 sentences, voice avocado_v2:vdc_3756 speed 135,
  69.913 s, 2097 frames, words scale 0.9766.
- Shots: 0-271 families arrive big top (day), 271-541 inside rings/
  lion/trapeze/bleachers, 541-904 coating barrels/canvas/candle wick,
  904-1192 flame/roof fire/band/families leaving, 1192-1443 exits
  helped/animals led out, 1443-1680 memorial golden, 1680-1858 safety
  clear exit/fire crew, 1858-2097 memorial callback golden.
- Audio: mix.wav 69.913 s 48 kHz stereo, -14.0 LUFS, TP -1.2 dBTP,
  music +3 / SFX -6; music dead stop at flame (30.149 s), warm return
  at memorial (48.113 s). SFX softened for memorial tone.
- World: cutaway striped big top, three rings, bleachers, trapeze,
  elephant/horse/lion, coating barrels + paraffin, giant candle,
  animal-chute bars, safety arch with green arrow (no text),
  extinguishers/hose, memorial wreath. Template douglas-bader-short.
- Kaggle: kaggle/CELLS.md — GPU T4x2 session, CPU SwiftShader render,
  Persistence Variables and Files, Internet on, never Save & Run All,
  42x50-frame chunks (last 47), verified-skip resume, stitch/mux/
  verify exactly 2097 frames 1440x2560.
- On finish: verify exactly 2097 frames, 1440x2560, 30 fps, ending,
  blackdetect; save out/hartford-circus/video.mp4; numbered delivery +
  Drive "3D 2k shorts" + title/hashtags. Next Kaggle story immediately.
