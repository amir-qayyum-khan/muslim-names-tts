# muslim-names-tts

Helps an LLM write Muslim/Arabic names so English TTS says them correctly.

**Scope: offline / phoneme-capable TTS only** (Kokoro, plus SSML engines such as Azure, Google, Polly, ElevenLabs Flash/Turbo v2). Text-to-video models (Kling, Flow/Omni, Veo, Runway) take no phonemes, so this does not apply to them: for those, keep the plain name spelling (see "Video models" below).

## What is here

- `skill/pronounce-names/lexicon.json`: 30 character names (15 m, 15 f) plus a few terms. Each has `ipa` (tuned by ear for Kokoro), `respell`, and `g` (m/f/null).
- `skill/pronounce-names/render.py ENGINE < script.txt`: rewrites names in a script.
  - `kokoro`: `[Name](/ipa/)` overrides
  - `ssml`: `<phoneme alphabet="ipa" ph="...">` (wrap in `<speak>`; ElevenLabs needs `enable_ssml_parsing`)
  - `respell`: hyphenated respelling, for engines with no phoneme input (e.g. OpenAI TTS)
- `skill/pronounce-names/suggest.py [-g m|f] [-n 5] [--seed N]`: suggests character names from the pool, with how to say them.
- `skill/pronounce-names/gen_samples.py MODEL_DIR OUT_DIR`: renders one WAV per name with Kokoro (`am_adam` for m, `af_heart` for f). Needs `pip install kokoro-onnx soundfile` and `kokoro-v1.0.onnx` + `voices-v1.0.bin` from the kokoro-onnx releases.
- `skill/pronounce-names/SKILL.md`: instructions for an LLM agent.
- `samples/`: the 30 generated WAVs.

## Lessons from tuning on Kokoro

- A leading stress mark (`ˈ`) on a one-word input starting with a vowel or `h` made Kokoro add a vowel before the name ("Ahamza"). Dropping the stress mark fixed it (`hæmzɑ`, `zuːnɑ`).
- Kokoro has no pharyngeal `ħ`; `x` exists in its vocabulary but sounds like "kh".
- Azure IPA `ph` cannot contain spaces, so multi-word names are split per word.
- Every IPA value was judged by ear by one listener. Treat them as starting points, not ground truth.

## Video models

Tested with the line "Hamza, meet Eshaal and Amir." on Flow (Omni 1.2 Flash, 360p), Kling 4.0 Flash (720p) and Kling 4.5 Preview (480p). Plain spelling was said correctly on all three. Respelling was fine on Flow and worse on Kling. Only 3 easy names were tested.

## Limits

Arabic sounds with no English phoneme (ع ح خ ق) are approximated. Listen to a sample before batch rendering.
