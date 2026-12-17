#!/usr/bin/env python3
"""Rewrite names in text for a TTS engine. Usage: render.py ENGINE < text
ENGINE: ssml (Azure/Google/Polly/ElevenLabs Flash v2) | kokoro | respell (OpenAI, any engine w/o phonemes)"""
import json, re, sys, pathlib
lex = json.loads((pathlib.Path(__file__).parent / "lexicon.json").read_text())
fmt = {
    "ssml": lambda w, e: f'<phoneme alphabet="ipa" ph="{e["ipa"]}">{w}</phoneme>',
    "kokoro": lambda w, e: f'[{w}](/{e["ipa"]}/)',
    "respell": lambda w, e: e["respell"],
}
eng = sys.argv[1]
text = sys.stdin.read()
for name in sorted(lex, key=len, reverse=True):  # longest first: "Abdul Rahman" before "Abdul"
    text = re.sub(rf"\b{re.escape(name)}\b", lambda m: fmt[eng](m.group(0), lex[name]), text, flags=re.I)
print(text)
if eng == "ssml":
    print("<!-- wrap in <speak>; ElevenLabs needs enable_ssml_parsing -->")
