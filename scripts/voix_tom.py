"""Voix « Tom 1 » : Piper fr_FR-tom-medium, vitesse B, plus de graves.
Usage : outils_voix/Scripts/python scripts/voix_tom.py [id ...]
Licence : ne jamais presenter cette voix comme celle d'une vraie personne ; indiquer « voix generee par IA »."""
import pathlib, subprocess, sys, warnings, wave
warnings.simplefilter("ignore")
import numpy as np
from piper import PiperVoice, SynthesisConfig
from script_video1 import V1

R = pathlib.Path(__file__).resolve().parent.parent
S = R / "voix_tom"; S.mkdir(exist_ok=True)
TIMBRE = "bass=g=4.5:f=170:w=0.7,equalizer=f=350:t=q:w=1:g=-1,treble=g=-1.5:f=7000"
v = PiperVoice.load(str(R / "modeles_piper" / "fr_FR-tom-medium.onnx")); r = v.config.sample_rate
LENT = {"p3": .77, "r1": .73}   # phrases difficiles, un peu moins vite
tot = 0
for ident, lu, _, pause in V1:
    if [a for a in sys.argv[1:] if a != "-p"] and ident not in sys.argv: continue
    m = [c.audio_int16_array for c in v.synthesize(lu, SynthesisConfig(length_scale=LENT.get(ident, .69)))]; sil = np.zeros(int(.15 * r), np.int16)
    x = np.concatenate([p for a in m for p in (a, sil)][:-1]); brut = S / f"{ident}_brut.wav"
    with wave.open(str(brut), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(x.tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(brut), "-af", "volume=-5dB," + TIMBRE, str(S / f"{ident}.wav")], check=True); brut.unlink()
    d = len(x) / r; tot += d + pause; print(f"{ident} {d:5.2f} s", "".join("".join(p) for p in v.phonemize(lu)) if "-p" in sys.argv else "")
print("total avec pauses", round(tot, 1))
