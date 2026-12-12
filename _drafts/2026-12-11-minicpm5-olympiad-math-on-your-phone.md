---
title: "MiniCPM5-15B-A2.5B: Olympiad-Level Math From a Model Built for Your Phone"
date: 2026-12-11
tags: ai
layout: article
excerpt: "OpenBMB and ModelBest have released MiniCPM5-15B-A2.5B, an Apache 2.0 mixture-of-experts model with 15B parameters and 2.5B active per token. They report a gold-medal score at China's 2026 Mathematical Olympiad finals and about 30 tokens per second on an iPhone 18 Pro Max using roughly 3 GB of memory."
---
Every few weeks a small model arrives that makes me rethink what "small" means. Right now it is MiniCPM5-15B-A2.5B from OpenBMB, the open-source community around Tsinghua University's NLP lab and the company ModelBest. It is a mixture-of-experts model with 15 billion parameters, of which only about 2.5 billion do the work for any given token, and it was designed from the start to run agents on phones and PCs. The team says it reached gold-medal level on olympiad math, and it ships with an unusually generous kit for fine-tuning. Let me walk you through what they released, how to read the claims, and how you could try it this week.

![A smartphone on a wooden desk beside a leather notebook, a brass compass, a wooden protractor and a cup of coffee in warm morning light, with a glowing lattice of light nodes rising from the screen where only a few nodes shine brightly](/assets/minicpm5-dec-11.jpg){: .align-center}

## What OpenBMB released

The details are on the [model card on Hugging Face](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B). The model has **15B total parameters and 2.5B active**, spread over 28 layers. All but the first layer are mixture-of-experts layers with 160 small experts, and each token is routed to 16 of them plus one shared expert. The context window is 524,288 tokens, the weights are under **Apache 2.0**, and thinking mode is on by default, with a simple switch to turn it off for quick answers.

The [ModelBest announcement](https://laotiantimes.com/2026/12/09/modelbest-and-openbmb-release-minicpm5-15b-a2-5b-the-first-on-device-model-to-reach-gold-medal-level-at-both-the-imo-and-the-cmo/) dates the release to December 4. It also lists day-one support from chip makers including AMD, Arm, Qualcomm, Intel and Rockchip, which tells you where this model is meant to live.

If you read my post on [small active models as the shape of local agents](/2026/10/14/small-active-models-local-agents.html), this is that idea taken a step further. You pay the memory cost of 15B parameters, but each token only touches 2.5B of them, so it runs at the speed of a much smaller model.

## The olympiad claims, read carefully

This is the headline, so I want to be precise about it. The model card describes two results:

- **China Mathematical Olympiad 2026 finals:** the team says the model took part officially, scored **123 out of 126**, and received gold-medal certification, graded on the same standard as the students. The announcement doesn't name the body that certified it.
- **International Mathematical Olympiad 2026:** a **self-evaluated** score of 32 out of 42, above the gold cutoff of 29. The announcement says the model's knowledge cutoff predates the competition. This one is not an official result, and the team says so. They have published their evaluation harness in the repo so others can check it.

On standard benchmarks, again on the team's own runs in thinking mode, the model scores 97.3 on AIME 2025 and 82.1 on LiveCodeBench v6, against 92.3 and 73.0 for Qwen3.6-35B-A3B. It is not a clean sweep, and I like that the table shows it. Qwen3.6 edges it on MMLU-Pro and on one of the tool-use tests. The comparison set doesn't include Alibaba's newer [Qwen4-35B-A3B](/2026/12/05/qwen4-35b-a3b-local.html), which landed the same week, so that is the head-to-head I would want to see next.

## Built for the phone in your pocket

The on-device numbers are the part that made me sit up. On an iPhone 18 Pro Max, the team reports about **52 tokens per second** with no memory limits, and about **30 tokens per second while using roughly 3 GB of memory**. The card says they trained the model's routing to get better at predicting which experts it will need next, so they can be loaded ahead of time. My reading is that this is the trick that lets a 15B model work within a phone's memory. iOS access is through their MiniCPM-V-Apps TestFlight build.

On a laptop or desktop the story is more familiar. The official repo provides GGUF builds for llama.cpp, Ollama and LM Studio, plus MLX for Apple silicon and GPTQ for GPUs. In the community [bartowski GGUF quants](https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF), the recommended Q4_K_M file is **9.78 GB**, so a 16 GB machine is a comfortable home for it.

## A gift for fine-tuners

This is where the release gets interesting for anyone who likes to adapt models. Alongside the finished model, OpenBMB published the checkpoints along the way:

- **Base**, straight out of pre-training
- **Midtrain**, before supervised fine-tuning
- **SFT**, after supervised fine-tuning and before reinforcement learning
- **The final release**, after RL and on-policy distillation from 22 specialist teacher models

That gives you a choice of starting point. If you want to teach the model a narrow format or domain without fighting its existing habits, the SFT or Midtrain checkpoint may be a cleaner base. The card also gives a sense of what the last stage is worth: RL plus distillation added an average of **7.85 points** on agent benchmarks over the SFT checkpoint.

The [GitHub repo](https://github.com/openbmb/minicpm) comes with Agent Skills, small instruction packs your coding agent can follow, for deployment and for fine-tuning with TRL and PEFT, LLaMA-Factory, ms-swift and unsloth. I love this trend. Instead of a README you skim, you get instructions your assistant can actually execute.

## Try it this week

If you have llama.cpp (build b12847 or later, per the card), this gets you a local server with a chat window at http://localhost:8080:

```bash
llama-server -hf bartowski/MiniCPM5-15B-A2.5B-GGUF:Q4_K_M --min-p 0
```

The card recommends `--min-p 0` because the default setting can cause repetition. For general thinking mode it suggests a temperature of 1.0 and top_p of 0.95.

A few honest notes before you build on it:

- **The benchmarks are the team's own.** The model card says the comparison numbers are mostly internal runs. Test it on your own tasks.
- **The IMO score is self-graded.** The CMO result is described as official, but I would like to see the certifying body named.
- **Phone speeds come from one flagship phone.** Your device and your context length will change the picture.
- **Thinking mode costs tokens.** For quick tool calls, turn it off and see whether quality holds for your use case.

## Why this makes me hopeful

A year or two ago, olympiad-level reasoning was something you rented from a data center. Now a team is shipping it with open weights, a license you can build a business on, its training checkpoints, and step-by-step skills for adapting it, all aimed at a phone. Even if the headline claims soften a little under independent testing, the direction is wonderful for builders.

So here is my suggestion. Pull the Q4_K_M build onto your laptop, give it a math or coding problem you actually care about, and watch how it thinks. Then try the same prompt with thinking turned off. If you are feeling adventurous, grab the SFT checkpoint and a few dozen examples from your own work, and see how far a small, focused fine-tune can take it. I would love to hear what you find.
