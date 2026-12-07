# Hartford Circus Fire picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 4.617, 2: 9.032, 3: 14.083, 4: 18.034, 5: 22.594, 6: 25.88, 7: 30.149, 8: 33.58, 9: 35.68, 10: 39.747, 11: 43.757, 12: 48.113, 13: 51.689, 14: 55.988, 15: 61.936, 16: 64.267, 17: 67.698}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[2]                       # 5.729 hook -> setting
SETTING_END = SENT[4]                    # 14.004 dangerous secret
HOOP = SENT[2]
SLIP = SENT[4]                           # nobody tested
BURST_SENT = SENT[7]                     # roll sentence (dropout)
BURST = SENT[9]                             # final list begins
NOWARN = SENT[6]
BLAST = SENT[7]                             # capsize completes
WALL = SENT[9] + 1.0
GALLONS = SENT[11]
WAVE = SENT[7]
TEA = SENT[14]
WAKE = SENT[12]
SNAP = SENT[7]
DIED2 = SENT[12]
LUCKILY = SENT[12]
UNLUCKY = SENT[10]
VAT = SENT[10]
HOOPS = SENT[10]
STRAIN = SENT[10]
BALLOON = SENT[14]
POP = SENT[14] + 1.0                              # bookcase tips
AFTER = SENT[15]
CENTURY = SENT[15]
THEATRE = SENT[16]
STILL = SENT[16]
END = DUR

# music dropout: silent from the impact sentence through the deadpan start
QUAKE = BURST_SENT
DROPOUT_START = QUAKE
RETURN = LUCKILY
CRASH = SNAP
BOWL_ANALOGY = BALLOON
LAKE = THEATRE

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
