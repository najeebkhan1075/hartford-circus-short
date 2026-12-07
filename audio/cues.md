# Hartford Circus Fire - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,355,828 samples = 69.913 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.4 LU, max momentary -8.5 LUFS, max short-term -12.0 LUFS
- Stems: voice -13.7 LUFS, music -24.7 LUFS, sfx -34.4 LUFS (voice gain +6.50 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 4.55 dB, active (>0.1 dB) on 15.10 % of samples, >0.5 dB on 6.55 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.3 LUFS
  Loudness range:
    LRA:         2.4 LU
    Threshold: -34.3 LUFS
    LRA low:   -15.5 LUFS
    LRA high:  -13.1 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-9.03 | -13.0 | -22.5 | -42.7 | -22.6 | 9.6 | 18.7 | 6.5 |
| setting | 9.03-18.03 | -13.6 | -24.1 | -30.8 | -23.4 | 9.7 | 8.7 | 4.0 |
| action | 18.03-30.15 | -14.0 | -24.7 | -39.8 | -25.1 | 11.2 | 24.3 | 8.2 |
| burst (dropout) | 30.15-48.11 | -13.5 | -50.2 | -32.1 | -32.1 | 18.6 | 21.0 | 14.1 |
| return | 48.11-55.99 | -14.0 | -26.0 | -37.6 | -25.8 | 11.7 | 10.3 | 4.9 |
| bowl | 55.99-61.94 | -13.5 | -25.0 | -35.1 | -24.5 | 11.0 | 11.7 | 6.2 |
| consequence | 61.94-64.27 | -12.2 | -22.7 | -40.6 | -22.6 | 10.5 | 10.6 | 3.0 |
| callback | 64.27-69.91 | -15.5 | -26.8 | -38.4 | -26.5 | 11.0 | 11.1 | 6.6 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -11.3, setting -8.9, action -6.8, return -8.7, bowl -8.2, consequence -7.9, callback -12.2, dropout -6.8.

Rides (music only, dB): 3.80-4.60 s -3.0, 29.40-30.10 s -4.0, 67.60-68.40 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 9.05 | 272 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 16.00 | 480 | action: soft oompah as Crick watches the hoop, snare roll crescendo into the dead stop |
| 18.10 | 543 | DEAD STOP on the burst - music silent through the burst, the wave and the deadpan |
| 42.35 | 1270 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes on 'Luckily, the brewery survived...' |
| 54.50 | 1635 | balloon: music-box theme A1 over the balloon analogy |
| 57.00 | 1710 | consequence: march returns soft, 6 whistlers, theme A1-A2 |
| 63.40 | 1902 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.20 | 2016 | final Bb chord on 'drowned in beer', rings out, faded to silence at 67.60 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.7 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | fairground air: breeze, distant birds (hook-setting) | -29 | -29.0 | -42.7 | +0.00 |
| 2 | 9.032 | 271.0 | family_murmur | circus crowd murmur | -10 | -16.0 | -29.7 | +0.00 |
| 3 | 18.034 | 541.0 | warning_clank | barrels and canvas frame clank | -7 | -13.0 | -26.7 | +0.00 |
| 4 | 30.149 | 904.5 | amb_blast (bed, integrated) | distant fire rumble bed, kept quiet | -24 | -24.0 | -37.7 | +0.00 |
| 5 | 30.149 | 904.5 | exploded_hit | small flame: soft whoosh and clink | -6 | -12.0 | -25.7 | +0.00 |
| 6 | 30.149 | 904.5 | fall_whistle | flame whoosh, soft | -6 | -12.0 | -25.7 | +0.00 |
| 7 | 30.149 | 904.5 | impact_boom | soft distant thud, then quiet | -20 | -26.0 | -39.7 | +0.00 |
| 8 | 35.680 | 1070.4 | release_clank | distant canvas tear, soft | -16 | -22.0 | -35.7 | +0.00 |
| 9 | 36.680 | 1100.4 | house_wreck | fire racing roof, distant whoosh | -5 | -11.0 | -24.7 | +0.00 |
| 10 | 39.747 | 1192.4 | hands_strain | crowd moving to exits, soft whoosh | -10 | -16.0 | -29.7 | +0.00 |
| 11 | 39.747 | 1192.4 | squeeze_creak | animal chute bars creak | -9 | -15.0 | -28.7 | +0.00 |
| 12 | 43.757 | 1312.7 | doors_smash | hose water and help outside, soft | -5 | -11.0 | -24.7 | +0.00 |
| 13 | 48.113 | 1443.4 | amb_farm2 (bed, integrated) | quiet fairground air returns (memorial-callback) | -30 | -30.0 | -43.7 | +0.00 |
| 14 | 48.113 | 1443.4 | chickens_gone | hushed memorial murmur | -13 | -19.0 | -32.7 | +0.00 |
| 15 | 55.988 | 1679.6 | cat_bell | extinguisher clink | -16 | -22.0 | -35.7 | +0.20 |
| 16 | 55.988 | 1679.6 | empty_swell | clear-exit arch swell | -10 | -16.0 | -29.7 | +0.00 |
| 17 | 56.988 | 1709.6 | empty_pop | soft pop | -14 | -20.0 | -33.7 | +0.00 |
| 18 | 61.936 | 1858.1 | survived_clank | memorial quiet clanks | -11 | -17.0 | -30.7 | +0.00 |
| 19 | 64.267 | 1928.0 | crater_steps | footsteps by memorial | -16 | -22.0 | -35.7 | +0.00 |
| 20 | 65.067 | 1952.0 | theatre_step | quiet footstep 2/3 by the memorial | -16 | -22.0 | -35.7 | +0.20 |
| 21 | 65.867 | 1976.0 | theatre_step | quiet footstep 3/3 by the memorial | -16 | -22.0 | -35.7 | +0.00 |
| 22 | 69.013 | 2070.4 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.7 | +0.30 |
