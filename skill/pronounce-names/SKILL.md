---
name: pronounce-names
description: Use when writing narration or voiceover scripts for English TTS that contain Muslim/Arabic names or terms (Muhammad, Aisha, Quran, Ramadan). Makes the TTS say them correctly.
---

# Pronounce names for TTS

Scope: offline or phoneme-capable TTS only (Kokoro, SSML engines). Not for text-to-video models; see "Video models" below.

1. Ask which TTS engine (or pick from the script's target). 
2. Look up each name in `lexicon.json` (ipa + respell). If missing, add an entry: IPA with stress marks, plus a hyphenated CAPS respelling. Never guess silently; flag new entries for the user to verify by ear.
3. Run `python3 render.py <engine> < script.txt`:
   - `ssml`: Azure, Google, Polly, ElevenLabs Flash/Turbo v2 (set enable_ssml_parsing). Not ElevenLabs v4.
   - `kokoro`: Kokoro `[word](/ipa/)` override.
   - `respell`: OpenAI TTS (no SSML), or anything else. Add `instructions` for gpt-4o-mini-tts.
4. Keep the original script untouched; deliver the rendered one separately.

## Video models (Kling, Flow/Omni)

Tested 2026-12-17 with "Hamza, meet Eshaal and Amir." at low res: Flow said both plain and respelled correctly; Kling 4.0 Flash and 4.5 Preview said plain correctly and respelled worse.
- Default: keep the plain spelling in the dialogue. Do NOT respell for Kling.
- Respelling is for engines without phonemes (OpenAI TTS) only.
- If a video model mangles a name, test a 3-5 s low-res clip before changing the spelling, or generate the audio with Kokoro (ssml/kokoro) and use that audio instead.
- Only 3 easy names tested; Hafsa, Zoona, Eshaal untested on video models.

Limits: Arabic sounds with no English phoneme (ع ح خ ق) are approximated. Generate a sample and listen before batch rendering.
