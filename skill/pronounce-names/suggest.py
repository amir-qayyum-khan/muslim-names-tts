#!/usr/bin/env python3
"""Suggest character names. Usage: suggest.py [-g m|f] [-n 5] [--seed N]"""
import argparse, json, pathlib, random
p = argparse.ArgumentParser()
p.add_argument("-g", choices="mf"); p.add_argument("-n", type=int, default=5); p.add_argument("--seed", type=int)
a = p.parse_args()
lex = json.loads((pathlib.Path(__file__).parent / "lexicon.json").read_text())
pool = [k for k, v in lex.items() if v["g"] and a.g in (None, v["g"])]
for k in random.Random(a.seed).sample(pool, min(a.n, len(pool))):
    print(f'{k} ({lex[k]["g"]})  say: {lex[k]["respell"]}')
