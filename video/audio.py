"""Synthesize the sound design and mix it with the voiceover for the RenRe WSD explainer."""
import numpy as np, soundfile as sf

SR = 48000
DUR = 38.5
N = int(SR * DUR)
rng = np.random.default_rng(7)


def tt(d):
    return np.arange(int(SR * d)) / SR


def band(x, lo, hi):
    """FFT band-pass (fine for short buffers and the music bed)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = ((f >= lo) & (f <= hi)).astype(float)
    # soften edges
    m = np.convolve(m, np.hanning(31) / np.hanning(31).sum(), mode="same")
    return np.fft.irfft(X * m, n=len(x))


def norm(x):
    p = np.max(np.abs(x)) or 1
    return x / p


sfx = np.zeros(N)
music = np.zeros(N)


def put(buf, t, x, g):
    i = int(t * SR)
    if i >= N:
        return
    j = min(N, i + len(x))
    buf[i:j] += g * x[: j - i]


# ---------- sound recipes ----------
def key(v=1.0):
    d = tt(0.035)
    n = band(rng.standard_normal(len(d)), 1800 * v, 6500)
    e = np.exp(-d * 180)
    th = np.sin(2 * np.pi * (180 * v) * d) * np.exp(-d * 120) * 0.5
    return norm(n * e + th)


def whoosh(d=0.6, lo=250, hi=2600):
    x = tt(d)
    n = rng.standard_normal(len(x))
    # time-varying brightness: blend a dark and a bright band
    dark, bright = band(n, lo, hi * 0.4), band(n, lo * 2, hi)
    u = x / d
    env = np.sin(np.pi * u) ** 2
    mix = dark * (1 - u) + bright * np.sin(np.pi * u)
    return norm(mix * env)


def riser(d=0.7):
    x = tt(d)
    u = x / d
    n = rng.standard_normal(len(x))
    lo, hi = band(n, 200, 1200), band(n, 1500, 7000)
    f = 220 + 700 * u ** 2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    env = u ** 2
    return norm((lo * (1 - u) + hi * u + tone) * env)


def pop(f0=900, f1=380, d=0.09):
    x = tt(d)
    f = np.linspace(f0, f1, len(x))
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 45))


def tick(f=2400):
    x = tt(0.04)
    return norm((np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * 2 * f * x)) * np.exp(-x * 140))


def click():
    x = tt(0.03)
    n = band(rng.standard_normal(len(x)), 1000, 5000) * np.exp(-x * 400)
    s = np.sin(2 * np.pi * 1400 * x) * np.exp(-x * 160) * 0.6
    return norm(n + s)


def tone(f, d=0.7):
    x = tt(d)
    return norm((np.sin(2 * np.pi * f * x) + 0.25 * np.sin(2 * np.pi * 4 * f * x) * np.exp(-x * 20)) * np.exp(-x * 6))


def chime():
    x = tt(1.8)
    s = sum(a * np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, a, k in
            [(1046.5, 1, 2.2), (1568, .7, 2.8), (2093, .45, 3.5), (2637, .25, 4.5)])
    return norm(s * (1 - np.exp(-x * 300)))


def thud():
    x = tt(0.5)
    f = np.linspace(85, 45, len(x))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 9)
    n = band(rng.standard_normal(len(x)), 60, 400) * np.exp(-x * 25) * 0.3
    return norm(s + n)


def paper():
    x = tt(0.07)
    n = band(rng.standard_normal(len(x)), 2000, 9000)
    return norm(n * np.sin(np.pi * x / 0.07) ** 3)


def shimmer(d):
    x = tt(d)
    u = x / d
    s = sum(np.sin(2 * np.pi * f * x + p) for f, p in [(1760, 0), (2217, 1), (2637, 2), (3520, 3)])
    trem = 0.6 + 0.4 * np.sin(2 * np.pi * 9 * x)
    return norm(s * trem * np.sin(np.pi * u) ** 2)


def sting():
    x = tt(3.0)
    bell = sum(a * np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, a, k in
               [(523.25, 1, 1.2), (659.25, .8, 1.4), (783.99, .7, 1.6), (987.77, .5, 1.9), (1046.5, .4, 2.2)])
    low = np.sin(2 * np.pi * 130.81 * x) * np.exp(-x * 0.9) * 0.6
    return norm((bell + low) * (1 - np.exp(-x * 200)))


# ---------- event list (seconds) ----------
put(sfx, 0.30, whoosh(0.5), .07)
put(sfx, 0.85, pop(700, 300), .10)
put(sfx, 1.05, pop(), .07)
for i in range(5):
    put(sfx, 1.27 + i * .09, tick(2000 + i * 120), .035)
for i in range(1, 4):
    put(sfx, 1.98 + i * .08, tick(2800), .03)
put(sfx, 2.55, whoosh(0.4), .06)
for i in range(5):
    put(sfx, 2.9 + i * .16, paper(), .07)
put(sfx, 3.68, tick(1800), .06)
put(sfx, 4.20, whoosh(0.45), .07)
for c in [4.85, 5.22, 5.58, 5.93]:
    put(sfx, c, click(), .07)
put(sfx, 4.78, tick(1800), .05)
put(sfx, 5.58, tick(1700), .05)
put(sfx, 5.97, thud(), .20)
put(sfx, 6.35, riser(0.7), .07)
put(sfx, 7.02, pop(1200, 600, .12), .07)
put(sfx, 7.05, whoosh(0.65, 300, 3200), .09)
# S2 typing
T2 = "I'm visiting the Mumbai office next week — plan my visit and book my desk."
put(sfx, 7.88, click(), .06)
for i, ch in enumerate(T2):
    tc = 7.95 + i * (1.65 / len(T2)) + rng.uniform(-.006, .006)
    put(sfx, tc, key(rng.uniform(.85, 1.15)), .035 if ch == ' ' else .055)
put(sfx, 9.85, click(), .09)
put(sfx, 9.90, pop(1000, 500), .06)
put(sfx, 9.95, whoosh(0.35, 400, 4000), .05)
# S3
put(sfx, 10.35, tick(2200), .04)
put(sfx, 10.55, whoosh(0.6), .07)
put(sfx, 10.80, whoosh(0.75, 200, 3000), .10)
for i in range(7):
    put(sfx, 11.15 + i * .08, tick(2600), .018)
q = "flight Mumbai"
for i, ch in enumerate(q):
    put(sfx, 11.5 + i * (0.6 / len(q)), key(rng.uniform(.9, 1.1)), .045)
x = tt(0.6)
put(sfx, 12.3, norm(np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1100, len(x))) / SR) * np.sin(np.pi * x / .6) ** 2), .025)
put(sfx, 12.9, tone(1318.5, .4), .05)
put(sfx, 13.05, click(), .06)
put(sfx, 13.60, tick(2000), .04)
put(sfx, 13.95, tick(2200), .04)
put(sfx, 14.30, pop(), .07)
put(sfx, 14.42, pop(1000, 450), .07)
put(sfx, 14.90, whoosh(0.6, 300, 3600), .08)
put(sfx, 15.40, pop(500, 250), .07)
put(sfx, 15.55, pop(450, 220), .07)
# S4
put(sfx, 15.30, whoosh(0.6), .07)
put(sfx, 15.45, whoosh(0.6, 200, 2400), .06)
for i in range(5):
    put(sfx, 17.55 + i * .12, pop(800 + i * 60, 400), .04)
for tm, f in [(19.45, 523.25), (19.85, 659.25), (20.25, 783.99)]:
    put(sfx, tm, tone(f), .08)
put(sfx, 20.80, tick(2200), .04)
# S5
put(sfx, 21.25, whoosh(0.5), .06)
put(sfx, 21.70, whoosh(0.85, 180, 3000), .10)
for i in range(9):
    put(sfx, 22.3 + i * .07, tick(2400), .015)
FT = [23.0, 23.55, 24.1, 24.65, 25.2, 25.75]
for f in FT:
    put(sfx, f - 0.42, whoosh(0.38, 600, 5000), .04)
    put(sfx, f - 0.02, click(), .045)
    for k in range(5):
        put(sfx, f + k * .05, key(rng.uniform(.9, 1.1)), .04)
    put(sfx, f + 0.30, tick(2600), .045)
put(sfx, 26.00, pop(900, 500), .06)
put(sfx, 26.55, click(), .09)
put(sfx, 26.60, whoosh(0.4), .04)
put(sfx, 27.12, click(), .10)
put(sfx, 27.15, whoosh(0.5, 300, 2500), .06)
put(sfx, 27.50, chime(), .10)
# S6
put(sfx, 28.55, whoosh(0.7, 200, 2600), .08)
for i in range(3):
    put(sfx, 28.8 + i * .15, pop(700 + i * 80, 350), .045)
put(sfx, 29.30, shimmer(0.8), .025)
put(sfx, 29.80, tick(1800), .04)
put(sfx, 30.75, tick(1900), .04)
put(sfx, 31.40, pop(), .06)
# S7
put(sfx, 33.00, whoosh(0.9, 120, 2200), .10)
put(sfx, 33.60, shimmer(1.3), .03)
put(sfx, 34.85, sting(), .11)

# ---------- music bed: 90 bpm ambient pad + soft arp ----------
beat = 60 / 90
chords = [[48, 55, 62, 64, 71], [45, 52, 59, 60, 67], [41, 48, 55, 57, 64], [43, 50, 57, 59, 64]]  # Cmaj9 Am9 Fmaj9 G6/9
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
seg = 8 * beat
tall = np.arange(N) / SR
pad = np.zeros(N)
for ci in range(int(DUR / seg) + 2):
    notes = chords[ci % 4]
    t0 = ci * seg
    i0 = int(max(0, t0 - 0.6) * SR)
    i1 = min(N, int((t0 + seg + 1.2) * SR))
    if i0 >= N:
        break
    x = tall[i0:i1] - t0
    env = np.clip((x + 0.6) / 1.4, 0, 1) * np.clip((seg + 1.2 - x) / 1.4, 0, 1)
    s = sum(np.sin(2 * np.pi * mf(m) * x) + 0.5 * np.sin(2 * np.pi * mf(m) * 1.003 * x + 1) for m in notes)
    pad[i0:i1] += s * env
pad = band(pad, 60, 1800)
arp = np.zeros(N)
step = beat / 2
for k in range(int(DUR / step)):
    t0 = k * step
    notes = chords[int(t0 // seg) % 4]
    m = notes[[1, 2, 3, 4, 3, 2][k % 6]] + 12
    x = tt(0.35)
    pl = (np.sin(2 * np.pi * mf(m) * x) + 0.2 * np.sin(2 * np.pi * 2 * mf(m) * x)) * np.exp(-x * 11)
    put(arp, t0, pl, 1.0)
sub = np.zeros(N)
for k in range(int(DUR / beat)):
    if k % 2 == 0:
        x = tt(0.3)
        put(sub, k * beat, np.sin(2 * np.pi * 55 * x) * np.exp(-x * 14), 1.0)
music = norm(pad) * 0.55 + norm(arp) * 0.22 + norm(sub) * 0.25
# arrangement: soft in, thinner under S1 tension, opens at S2, swell on end card
lvl = np.interp(tall, [0, 2.0, 6.8, 7.3, 33.0, 34.8, 37.6, 38.5], [0, .7, .7, 1, 1, 1.25, 1.1, 0])
music *= lvl

# ---------- voiceover ----------
vo = np.zeros(N)
VO_T = [0.5, 7.2, 10.6, 15.9, 22.0, 29.8, 33.5]
for i, t0 in enumerate(VO_T):
    a, sr = sf.read(f"audio/vo{i+1}.wav")
    if a.ndim > 1:
        a = a.mean(1)
    # resample 24k -> 48k (linear is fine for speech at 2x)
    xi = np.arange(int(len(a) * SR / sr)) * sr / SR
    a = np.interp(xi, np.arange(len(a)), a)
    put(vo, t0, a, 1.0)
vo = vo / (np.sqrt(np.mean(vo[vo != 0] ** 2)) + 1e-9) * 0.12  # speech RMS ≈ -18 dBFS

# duck music under the voice (smoothed)
active = (np.abs(vo) > 0.002).astype(float)
win = int(0.25 * SR)
active = np.convolve(active, np.ones(win) / win, mode="same")
duck = 1 - 0.45 * np.clip(active * 3, 0, 1)
music_rms = np.sqrt(np.mean(music ** 2)) + 1e-9
music = music / music_rms * 0.022 * duck   # bed ≈ -33 dBFS, -38 under VO

mix = vo + music + sfx * 0.9
peak = np.max(np.abs(mix))
if peak > 0.95:
    mix *= 0.95 / peak
st = np.stack([mix, mix], 1)
# tiny stereo width on the music bed and sfx
st[:, 0] += 0.0
sf.write("out/mix.wav", st, SR, subtype="PCM_24")
print("peak", round(float(np.max(np.abs(mix))), 3), "music rms", round(float(np.sqrt(np.mean(music ** 2))), 4))
