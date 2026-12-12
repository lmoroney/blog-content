---
title: "Cohere Transcribe 2 Nano: Accurate Speech Recognition in 450M Parameters"
date: 2026-12-09
tags: ai
layout: article
excerpt: "Cohere has released Transcribe 2 (2B) and Transcribe 2 Nano (450M), open-weight speech recognition models under Apache 2.0 with word-level timestamps and language detection across 14 languages. Cohere reports 4.39% English word error rate for the 2B model and 5.22% for Nano, both ahead of Whisper large-v3."
---
I have a soft spot for speech recognition, because it is the piece that turns a pile of models on your desk into something you can actually talk to. This week Cohere released Transcribe 2, and alongside it a small sibling called Transcribe 2 Nano at just 450 million parameters. Both are open weights under Apache 2.0, both add word-level timestamps and automatic language detection, and Nano is designed to run on your own devices. Let me walk you through what Cohere announced, what the numbers say, and how you could try it this week.

![A small silver microphone on a wooden desk in warm evening light, in front of an open laptop showing soft glowing sound waves flowing into neat lines of abstract light, with a notebook and a steaming cup of tea nearby](/assets/transcribe-nano-dec-09.jpg){: .align-center}

## What Cohere released

According to [Cohere's announcement](https://cohere.com/blog/transcribe-2), released on December 7, there are two models. **Transcribe 2** has 2 billion parameters, the same size as the first Cohere Transcribe from March. **Transcribe 2 Nano** has **450 million parameters**. Both were trained from scratch on a Conformer-style encoder-decoder design, and both are on Hugging Face as [cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) and [cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano).

They cover 14 languages: English, French, German, Italian, Spanish, Portuguese, Greek, Dutch, Polish, Mandarin Chinese, Japanese, Korean, Vietnamese and Arabic. The new features are the ones I always end up wanting in a real project:

- **Word-level timestamps**, so you know exactly when each word was spoken.
- **Automatic language detection**, so you don't have to tell it what it is listening to.
- **Two transcript modes**: verbatim, which keeps the "ums" and repetitions, and clean, which is better for dictation.

## What the numbers say

All of these figures come from Cohere's own evaluation, so read them as the company's claims until others reproduce them.

On the English portion of Hugging Face's Open ASR Leaderboard, averaged over seven datasets, Cohere reports a word error rate of **4.39%** for Transcribe 2. That is almost two points better than its March model and about three and a half points better than Whisper large-v3. Nano scores **5.22%** on the same average. [The Decoder](https://the-decoder.com/coheres-transcribe-2-tops-open-weight-speech-recognition-benchmarks/) notes that this puts Transcribe 2 first among open models on both the English and multilingual tracks, and that Nano matches the original Transcribe's accuracy at a quarter of the size.

The Nano results are the part that excites me most. Cohere says that among open models under 1B parameters it was the most accurate on five of the six benchmarks it tested, and that it beat Parakeet TDT 0.6B v3 and Qwen3-ASR-0.6B on all six. On English, Cohere says it also beats two commercial systems, ElevenLabs Scribe v3 and Mistral's Voxtral Mini Transcribe 3.

The bigger model is not a clean sweep, and I appreciate that Cohere's own tables show it. On the six-language European average, Transcribe 2 lands at 2.55%, just behind ElevenLabs Scribe v3 at 2.45%. On some code-switching and in-the-wild tests, Microsoft's MAI-Transcribe-2 does better. That honesty makes the wins easier to trust.

## Built for messy, real audio

Clean benchmark recordings are one thing. Kitchens, meeting rooms and car journeys are another. Cohere put a lot of attention on harder audio, and the results are encouraging:

- On CHiME-6, recorded with distant microphones, Transcribe 2 scores 13.26% and Nano 14.92%, against 20.29% for Whisper large-v3.
- Cohere says Transcribe 2 ranks first on the Far-Field ASR Leaderboard.
- On long-form audio across six datasets, the two models score 7.77% and 8.20%.

Error rates like 13% sound high until you remember how hard distant, overlapping speech is. For a home assistant or a meeting recorder, these are the numbers I would watch.

## Running it yourself

Nano's [model card](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) describes it as suited to on-device use and low-latency work, and the community tooling is already in place. The card points to **mlx-audio** for native inference on Apple silicon, to **CrispASR** for GGUF builds on CPU and GPU, and to a Rust port. Cohere also lists dictation apps that support it, including Superwhisper and Handy. The Handy developer described Nano as "basically perfect" for day-to-day dictation.

If you prefer Python, the [model card for the 2B model](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) gives a Transformers quickstart. It needs Python 3.11 or later and the development version of Transformers from GitHub, because the model code hasn't shipped in a release yet. Swap in the Nano repo name to try the small one:

```python
from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor

model_id = "CohereLabs/cohere-transcribe-2.0-nano"
processor = AutoProcessor.from_pretrained(model_id)
model = AutoModelForSpeechSeq2Seq.from_pretrained(model_id, device_map="auto")

inputs = processor.apply_transcription_request("your-audio.wav", language="en").to(model.device, dtype=model.dtype)
outputs = model.generate(**inputs)
print(processor.decode(outputs, skip_special_tokens=True, audio_chunk_index=inputs["audio_chunk_index"])[0])
```

Audio longer than 35 seconds is split automatically at quiet points and stitched back together. For serving, there is a separate vLLM build with an OpenAI-compatible transcription endpoint.

## What I would check first

A few honest notes before you build on it:

- **The benchmarks are Cohere's.** They are on public leaderboards, which helps, but I would test on my own audio, with my own accents and microphones, before trusting any of it.
- **No published hardware requirements.** Neither model card gives a memory footprint or minimum device, so measure on your own laptop or phone.
- **It is not a streaming model.** Transcription works on recorded audio. vLLM offers a workaround that segments speech as it comes in.
- **No speaker labels and no custom vocabulary.** You would pair it with a separate diarization model for meetings, and specialist terms may trip it up.
- **Short clips need a hint.** On clips under four seconds, Cohere recommends passing the language explicitly, because errors rise with auto-detection.

## Why this makes me hopeful

A few years ago, good multilingual speech recognition meant sending your audio to a cloud service. Now a 450M model with word timestamps, released under a license you can build a business on, is ready to download. That changes what one developer can make on a weekend: a private dictation tool, a searchable archive of your own recordings, captions for a video, or the ears for a local voice assistant.

So here is my suggestion for this week. Pick an hour of audio you care about, a podcast episode, a lecture, or a recording of your own team meeting with permission, and run Nano on it on your own machine. Look at the timestamps, look at the mistakes, and ask what you could build if this ran quietly in the background on every device you own. I would love to hear what you try.
