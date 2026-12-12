---
title: "VisionPsy2: A Vision Model Under 1B That Reads Documents on Your Phone"
date: 2026-12-08
tags: ai
layout: article
excerpt: "Tether's QVAC team has released VisionPsy2, two open vision-language models at 850M and 490M parameters under Apache 2.0. The company says the 850M model matches Qwen3.5-2B on a 26-benchmark average and answers about an image on a Galaxy S26+ in under 4 seconds using about 1.2 GB of memory."
---
I keep coming back to one question with small models: what can I actually run on the device in my pocket, with nothing leaving it? This week gave a lovely answer. Tether's QVAC research team released VisionPsy2, a pair of open vision-language models at **850M** and **490M** parameters, built to read documents, charts and photos right on a phone. The company says the larger one matches a model more than twice its size. I want to walk you through what they released, how they squeezed so much into so little, and how you can try it yourself this week.

![A smartphone lying on a warm wooden desk beside a printed bar chart and a paper receipt, its screen glowing softly as if reading the page, with a cup of tea and a desk lamp in the background](/assets/visionpsy2-dec-08.jpg){: .align-center}

## What was released

On December 3, the team published [a Hugging Face blog post](https://huggingface.co/blog/qvac/visionpsy2-blog) introducing two models: [VisionPsy2-850M](https://huggingface.co/qvac/VisionPsy2-850M) and VisionPsy2-490M. Both start from Qwen3.5-0.8B. The 850M model keeps that full architecture, and the 490M model is a compressed version of it.

They handle document and chart understanding, visual perception, reasoning and instruction following, with multi-image and multi-turn conversations. The context length is 131,072 tokens. Weights come as safetensors and GGUF, so you can use Transformers or vLLM on a server, or llama.cpp on a laptop or phone.

The license is Apache 2.0. One thing to note: the blog post also says the weights are released "for research and educational purposes." [Let's Data Science](https://letsdatascience.com/news/tether-ai-research-releases-visionpsy2-sub-1b-on-device-visi-0f4f96b5) flagged that wording too and suggests reading the model card terms before any commercial use. I agree. It takes five minutes and saves surprises later.

## The numbers, and how to read them

Across a 26-benchmark average, the team reports:

- **VisionPsy2-850M:** 69.30
- **Qwen3.5-2B:** 69.25
- **VisionPsy2-490M:** 60.98
- **Qwen3.5-0.8B (the starting point):** 59.70

So the 850M model goes up nearly ten points from its own base and lands level with a 2B model. That 0.05-point gap is effectively a tie, and Let's Data Science says the same. The more meaningful story is the climb from 59.70 to 69.30 without adding a single layer.

Some of the individual scores are strong for this size. The blog reports 95.55% on DocVQA (Qwen3.5-2B gets 95.83%) and 81.20% on ChartQA. On instruction following, the 850M model leads Qwen3.5-2B, 73.2 to 70.4, and it trails a little on reasoning and knowledge, 63.6 to 64.3. [Crypto Briefing](https://cryptobriefing.com/tether-ai-visionpsy2-hugging-face-top-10/) adds that LFM3-VL-2B scored 68.36 on the same average, and that the models reached Hugging Face's top 10 trending list for sub-1B models within four days.

Every one of these numbers comes from the team's own evaluation pipeline, which used VLMEvalKit with Qwen3.6-27B as the judge for open-ended answers. Nobody has independently replicated them yet. I would treat them as a strong reason to test, and then test on your own images.

## How they got so much into so little

This is the part I find most inspiring, because every step is a technique you can learn and use yourself. The blog lays out the recipe:

1. **Distillation.** During supervised fine-tuning, the small model learned from the top-8 output probabilities of a bigger teacher, Qwen3.5-2B. It learns how the teacher spreads its confidence, which carries far more signal than the right answer alone.
2. **Specialist reinforcement learning.** The team ran about **40 short GRPO runs**, each focused on one skill, scored by programmatic checkers or the judge model.
3. **Merging.** Those specialists were folded back into one model with task-vector merging.
4. **Alignment.** A final pass with on-policy DPO and alignment GRPO.

For the 490M model they went further. They cut the depth from 24 layers to 16, pruned the MLP width, and trimmed the vocabulary, which together removed **44%** of the base model's parameters. Then they used distillation to recover quality. The result keeps about 88% of the 850M model's score.

If you have been following my posts on fine-tuning, you will recognize the theme. A good small base, a strong teacher, and focused training on the skills you care about can take a model a very long way. None of this needed a giant cluster of new pretraining.

## Does it really run on a phone?

The team measured on real handsets with llama.cpp and 4-bit builds. On a Galaxy S26+, with a 512 by 512 image:

- **850M:** first token in 2.08 seconds, an answer in under 4 seconds, about 1.2 GB of memory, and 74.9 tokens per second while generating.
- **490M:** first token in 1.86 seconds, about 2.9 seconds to answer, about 0.8 GB of memory, and 120.5 tokens per second.

Those are phone numbers that make private, offline features realistic: reading a receipt, describing a scene for someone with low vision, pulling data out of a chart, all without sending the picture anywhere. The model card lists exactly these kinds of uses, including assistive perception and private edge robotics.

## Try it this week

The easiest start is the [GGUF build](https://huggingface.co/qvac/VisionPsy2-850M-GGUF). The recommended 4-bit file is 464 MB, plus a 114 MB vision projector, so the whole thing is under 600 MB. With a recent llama.cpp build, the model card gives this command:

```bash
llama-mtmd-cli \
  -m VisionPsy2-850M-GGUF/VisionPsy2-850M-q4_k_m-imat.gguf \
  --mmproj VisionPsy2-850M-GGUF/mmproj-VisionPsy2-850M-q8.gguf \
  --image image.jpg \
  -p "Describe this image." \
  -n 256 -c 131072 --temp 0 --jinja -ngl 99 \
  --image-min-tokens 64 --image-max-tokens 16384
```

Use `-ngl 0` if you want to run on CPU only. If you serve it with `llama-server`, the card has a useful tip: pass `enable_thinking` as false in the chat template settings, or the answer ends up in the reasoning field and the content comes back empty. In Python, the model loads with the standard Transformers classes and needs no custom code.

Here is what I would do with an afternoon. Gather twenty images from your real work, such as receipts, slides, whiteboard photos and charts. Ask each model the same questions, and score the answers yourself. That small test will tell you more than any leaderboard about whether this fits your app.

## Why this makes me hopeful

A year ago, a vision model that could read a dense chart felt like a cloud feature. Now one fits in less memory than a photo editing app and runs on a phone. Better still, the path to get there is open and well documented: distill, specialize, merge, align, and prune with care.

That is great news for builders. You do not need to train a model from scratch to make something genuinely useful and private. Pick a good small base, learn the techniques, and focus on the job your users actually need done. I would love to hear what you build with it.
