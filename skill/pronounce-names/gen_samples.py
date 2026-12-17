#!/usr/bin/env python3
"""Usage: gen_samples.py MODEL_DIR OUT_DIR  (needs kokoro-onnx + soundfile, kokoro-v1.0.onnx + voices-v1.0.bin)"""
import sys, json, pathlib, soundfile as sf
from kokoro_onnx import Kokoro
M, O = sys.argv[1:3]; pathlib.Path(O).mkdir(exist_ok=True)
k = Kokoro(f"{M}/kokoro-v1.0.onnx", f"{M}/voices-v1.0.bin")
lex = json.loads((pathlib.Path(__file__).parent / "lexicon.json").read_text())
vocab = set(k.tokenizer.vocab)
for n, e in lex.items():
    if not e["g"]: continue
    bad = [c for c in e["ipa"] if c not in vocab]
    if bad: print("UNKNOWN IPA", n, bad)
    a, sr = k.create(e["ipa"], voice="af_heart" if e["g"] == "f" else "am_adam", lang="en-us", is_phonemes=True)
    sf.write(f"{O}/{n}.wav", a, sr)
