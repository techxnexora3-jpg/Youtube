"""Background music for ExcelNova videos (owner 2026-12-23: "background that people like").

Lo-fi / chill-hop bed, generated in code (no samples, no copyright):
soft electric-piano 7th chords, warm sine bass, swung kick/snare/hats, light vinyl crackle,
low-passed for warmth. Each video gets its own key, chord progression and tempo (seeded by the
video slug), so the channel doesn't repeat one loop.
The voice "ducks" the music: while someone speaks the bed drops ~11 dB, between lines it comes back.

    from music import make_bed, mix_with_voice
    bed = make_bed(dur, SR, seed=C["slug"])
    audio = mix_with_voice(bed, voice, SR)   # voice: float array, same length
"""
import hashlib
import numpy as np

# progressions in semitones from the key root: (chord root offset, chord type)
MAJ7, MIN7, DOM7, MIN9 = (0, 4, 7, 11), (0, 3, 7, 10), (0, 4, 7, 10), (0, 3, 7, 10, 14)
PROGS = [
    [(2, MIN7), (7, DOM7), (0, MAJ7), (9, MIN7)],      # ii  V  I  vi
    [(0, MAJ7), (9, MIN7), (2, MIN7), (7, DOM7)],      # I  vi  ii  V
    [(9, MIN9), (5, MAJ7), (0, MAJ7), (7, DOM7)],      # vi IV  I  V
    [(5, MAJ7), (4, MIN7), (2, MIN7), (0, MAJ7)],      # IV iii ii  I
    [(0, MAJ7), (5, MAJ7), (4, MIN7), (9, MIN9)],      # I  IV iii vi
]
KEYS = [48, 50, 51, 53, 55, 56]   # MIDI roots: C3 D3 Eb3 F3 G3 Ab3


def _hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def _onepole(x, sr, tau=None, fc=None):
    """One-pole low-pass via FFT convolution with its (truncated) impulse response — numpy only."""
    a = np.exp(-1 / (tau * sr)) if tau else np.exp(-2 * np.pi * fc / sr)
    L = int(min(len(x), np.ceil(np.log(1e-5) / np.log(a)) + 1))
    h = (1 - a) * a ** np.arange(L)
    n = len(x) + L - 1; N = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(h, N), N)[:len(x)]


def _lowpass(x, sr, fc):
    return _onepole(x, sr, fc=fc)


def _add(buf, sig, start):
    if start >= len(buf): return
    e = min(len(buf), start + len(sig)); buf[start:e] += sig[:e - start]


def make_bed(dur, sr=44100, seed="excelnova"):
    h = int(hashlib.md5(str(seed).encode()).hexdigest(), 16)
    rng = np.random.default_rng(h % (2 ** 32))
    bpm = 82 + h % 11                       # 82–92 bpm
    key = KEYS[(h >> 8) % len(KEYS)]
    prog = PROGS[(h >> 16) % len(PROGS)]
    swing = 0.56 + ((h >> 24) % 5) * 0.01   # 0.56–0.60
    beat = 60.0 / bpm; bar = 4 * beat
    n = int(dur * sr)
    keys_ = np.zeros(n); bass = np.zeros(n); drums = np.zeros(n)

    def epiano(freqs, length):
        k = np.arange(int(length * sr)); t = k / sr
        env = np.minimum(1, t / 0.012) * np.exp(-t * 1.6)
        trem = 1 + 0.06 * np.sin(2 * np.pi * 4.5 * t)
        s = np.zeros_like(t)
        for f in freqs:
            for p, amp in ((1, 1.0), (2, 0.28), (3, 0.08), (4, 0.04)):
                s += amp * np.sin(2 * np.pi * f * p * t * (1 + rng.normal(0, 0.0008)))
        return s * env * trem / len(freqs)

    nbars = int(np.ceil(dur / bar)) + 1
    for b in range(nbars):
        root_off, kind = prog[b % len(prog)]
        root = key + root_off
        notes = [root + 12 + iv for iv in kind]          # voiced an octave up
        t0 = b * bar
        # chord: hit on 1, softer re-hit on the "and" of 2 (swung)
        _add(keys_, 0.55 * epiano([_hz(m) for m in notes], bar * 0.9), int(t0 * sr))
        _add(keys_, 0.30 * epiano([_hz(m) for m in notes[1:]], bar * 0.45), int((t0 + beat * (1 + swing)) * sr))
        # bass: root on 1, fifth on the swung "and" of 3
        for when, semis, ln in ((0, 0, beat * 1.8), (beat * (2 + swing), 7, beat * 0.9)):
            k = np.arange(int(ln * sr)); t = k / sr
            env = np.minimum(1, t / 0.01) * np.exp(-t * 2.2)
            f = _hz(root - 12 + semis)
            _add(bass, (np.sin(2 * np.pi * f * t) + 0.15 * np.sin(4 * np.pi * f * t)) * env * 0.5, int((t0 + when) * sr))
        # drums
        for q in range(4):
            tb = t0 + q * beat
            if q in (0, 2) or (q == 3 and rng.random() < 0.3):
                k = np.arange(int(0.3 * sr)); t = k / sr
                kick = np.sin(2 * np.pi * (48 + 70 * np.exp(-t * 35)) * t) * np.exp(-t * 9)
                _add(drums, 0.55 * kick, int((tb + (beat * swing if q == 3 else 0)) * sr))
            if q in (1, 3):
                k = np.arange(int(0.22 * sr)); t = k / sr
                sn = (rng.standard_normal(len(k)) * 0.6 + np.sin(2 * np.pi * 190 * t) * 0.4) * np.exp(-t * 18)
                _add(drums, 0.22 * sn, int(tb * sr))
            for half, off in ((0, 0.0), (1, beat * swing)):
                k = np.arange(int(0.04 * sr)); t = k / sr
                hat = np.diff(rng.standard_normal(len(k) + 1)) * np.exp(-t * 90)
                _add(drums, (0.05 + 0.03 * rng.random()) * hat, int((tb + off) * sr))

    keys_ = _lowpass(keys_, sr, 2600)
    drums = _lowpass(drums, sr, 6500)
    # vinyl: soft hiss + sparse crackle
    vinyl = _lowpass(rng.standard_normal(n), sr, 3000) * 0.006
    clicks = np.zeros(n); idx = rng.integers(0, n, size=int(dur * 6)); clicks[idx] = rng.uniform(-0.12, 0.12, size=len(idx))
    vinyl += _lowpass(clicks, sr, 4000)
    mix = 0.95 * keys_ + 0.85 * bass + 0.75 * drums + vinyl
    tt = np.arange(n) / sr
    mix *= np.minimum(1, tt / 0.6) * np.minimum(1, (dur - tt) / 1.2)      # fade in / out
    return mix / (np.max(np.abs(mix)) + 1e-9)


def mix_with_voice(bed, voice, sr=44100, bed_level=0.16, duck_to=0.28, voice_level=0.85):
    """bed and voice: float arrays of equal length. Returns the clipped mix (mono)."""
    v = voice / (np.max(np.abs(voice)) + 1e-9) * voice_level
    # voice activity envelope: fast attack (40 ms), slow release (350 ms)
    env = _lowpass(np.abs(v), sr, 12)
    active = (env > 0.02).astype(float)
    g_act = np.maximum(_onepole(active, sr, tau=0.04), _onepole(active, sr, tau=0.35))
    gain = bed_level * (1 - (1 - duck_to) * np.clip(g_act, 0, 1))
    return np.clip(bed * gain + v, -1, 1)
