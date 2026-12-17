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

## Usage example

Suggest character names:

```
$ python3 skill/pronounce-names/suggest.py -g f -n 3 --seed 1
Khadija (f)  say: kha-DEE-jah
Safiya (f)  say: sah-FEE-yah
Sara (f)  say: SAH-rah
```

Rewrite a script for your TTS engine (`story.txt`: `Hamza told Eshaal that Amir and Hafsa were late.`):

```
$ python3 skill/pronounce-names/render.py kokoro < story.txt
[Hamza](/hæmzɑ/) told [Eshaal](/iːʃːɑːl/) that [Amir](/ɑːˈmiːɹ/) and [Hafsa](/hæfsɑ/) were late.

$ python3 skill/pronounce-names/render.py ssml < story.txt
<phoneme alphabet="ipa" ph="hæmzɑ">Hamza</phoneme> told <phoneme alphabet="ipa" ph="iːʃːɑːl">Eshaal</phoneme> ...

$ python3 skill/pronounce-names/render.py respell < story.txt
HAM-za told eee-SHH-aal that ah-MEER and HAF-sa were late.
```

The `kokoro` output uses the Misaki `[word](/phonemes/)` syntax. The samples in this repo were made differently and that path is the one actually tested: pass the IPA straight to `kokoro-onnx`:

```python
import json, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
ipa = json.load(open("skill/pronounce-names/lexicon.json"))["Hamza"]["ipa"]
audio, sr = k.create(ipa, voice="am_adam", lang="en-us", is_phonemes=True)
sf.write("Hamza.wav", audio, sr)
```

Use with an LLM: copy `skill/pronounce-names/` into `~/.claude/skills/`, then ask it to write a story or narration script. It picks names from the lexicon (or suggests them with `suggest.py`), adds any new name with a flagged IPA guess, and runs `render.py` for your engine.

## Lessons from tuning on Kokoro

- A leading stress mark (`ˈ`) on a one-word input starting with a vowel or `h` made Kokoro add a vowel before the name ("Ahamza"). Dropping the stress mark fixed it (`hæmzɑ`, `zuːnɑ`).
- Kokoro has no pharyngeal `ħ`; `x` exists in its vocabulary but sounds like "kh".
- Azure IPA `ph` cannot contain spaces, so multi-word names are split per word.
- Every IPA value was judged by ear by one listener. Treat them as starting points, not ground truth.

## Video models

Tested with the line "Hamza, meet Eshaal and Amir." on Flow (Omni 1.2 Flash, 360p), Kling 4.0 Flash (720p) and Kling 4.5 Preview (480p). Plain spelling was said correctly on all three. Respelling was fine on Flow and worse on Kling. Only 3 easy names were tested.

## Limits

Arabic sounds with no English phoneme (ع ح خ ق) are approximated. Listen to a sample before batch rendering.
