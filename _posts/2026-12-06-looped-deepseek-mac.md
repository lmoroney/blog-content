---
title: "A $44 Adapter Helps a 552B Model Think Better on a Mac"
date: 2026-12-06
tags: ai
layout: article
excerpt: "Developer Jason Titus trained a 35M-parameter loop adapter for DeepSeek-V4.1-Flash on a single GPU for under $50. On his coding tests it lifts the 1.75-bit Mac build from 57.6% to 75.8%, matching full-precision stock, and runs at about 24 tokens per second on an M5 Max."
---
This week I read a project write-up that made me grin, because it brings together the two things I care about most right now: running big models locally, and making them your own with a little fine-tuning. Developer Jason Titus took DeepSeek-V4.1-Flash, a 552 billion parameter model, left every one of its weights untouched, and trained a tiny adapter that lets a slice of the model think twice. The training cost him about $44 on a single GPU. On his coding tests, it pulls a heavily compressed version of the model running on a Mac back up to the level of the full-precision original. Let me walk you through what he built, what the numbers say, and what I would check before getting too excited.

![A laptop on a wooden desk in warm evening light, with a stack of glowing glass layers floating above it and an amber ribbon of light looping through the middle of the stack, beside a notebook and a cup of tea](/assets/looped-deepseek-dec-06.jpg){: .align-center}

## What Titus built

The full story is in his post, [Looped DeepSeek-V4.1](https://blog.tiltastech.com/projects/looped-deepseek-v41-recurrent-depth/), published December 1 and updated with a v4.1 release on December 4. The base is DeepSeek-V4.1-Flash-1017, a mixture-of-experts model. All of the base weights stay frozen.

What he adds is a small recurrent loop adapter of roughly **35 million parameters**, about 0.006% of the model. [Pasquale Pillitteri's summary](https://pasqualepillitteri.it/en/news/38443/looped-deepseek-v41-552b-model-runs-on-a-mac) puts it at about 71 MB in BF16. The model's first 24 layers run once, as normal. Layers 24 to 35 then become a loop that the model can pass through two or three times, and layers 36 to 39 run once at the end to produce the answer.

If you read my post on [NVIDIA's looped Dory model](/2026/10/19/looped-model-depth-dial.html), the idea will feel familiar: give the model another pass over the same material, like reading a hard paragraph twice. The difference here is that nobody pretrained this model to loop. Titus taught an existing frontier model to do it with a small add-on.

My favorite design choice is a safety net. On the first pass the adapter contributes nothing, so with one pass the output is, in his words, "bit-for-bit identical to stock DeepSeek-V4.1." You can always turn it back into the original model.

## Fine-tuning on a budget

This is the part I want every builder to notice. Titus trained the adapter with supervised fine-tuning on a single GPU. His post puts the cost at about **$44** for 300 training steps, plus about $22 for 60 more steps for the v4.1 release, so well under $50 for each run.

That is what I love about fine-tuning right now. You do not need to retrain a giant model to change how it behaves. A focused adapter, a clear goal and a few hours of one GPU can do surprising things. That idea is at the heart of my book, [*Fine-Tuning AI*](https://t.co/ccMTtmviP1), which walks through PEFT, LoRA and adapters on your own data, and this project is a lovely real-world example of the approach.

There is also a decoding trick in the mix called LoopCD, from the paper [Decoding Looped Transformers Better for (Almost) Free](https://arxiv.org/abs/2610.02185). It needs no training. Because earlier passes through the loop make weaker guesses than the final pass, LoopCD compares the two and uses the difference to choose better tokens. Titus uses it in his strongest configurations.

## What the numbers say

All of these are Titus's own results on LiveCodeBench v6 coding problems, so treat them as one careful developer's measurements.

On a 53-problem set run on the same engine for both models, three loops plus LoopCD scored **90.6%** against 88.7% for stock with a 64k token budget, and 84.9% against 79.2% with a 32k budget. On 20 brand-new hard problems it scored 90% against 80%. He also reports that median thinking tokens fell by **37.4%**, so the looped model reached its answers with less written-out reasoning.

The headline for Mac users is the compressed build. At 1.75 bits per weight, stock DeepSeek scored 57.6% (19 of 33) on his test set, against 75.8% at full precision. With the adapter and LoopCD, the 1.75-bit build scored **75.8%** (25 of 33), matching full-precision stock. On four long-chain proof problems, the stock 1.75-bit build solved one and the looped version solved all four. That is why his post subtitle is "Rescuing 1.75-Bit Local Macs."

He is also refreshingly clear about where it does not shine. On a 19-task multi-turn bug-fixing test, the v4.1 release scored 26.3% against 15.8% for stock, but his earlier adapter scored 52.6%, so agent results are mixed. Looping also costs speed: on NVIDIA GPUs with vLLM, two loops run at about 0.67 times stock speed, and three loops with LoopCD at about 0.50 times.

## Running it on your own Mac

Here is what you need, from his post and the [eval kit on GitHub](https://github.com/jasontitus/dsv41-loop-eval): a Mac with **64 GB** or more of memory (he calls 48 GB "adventurous"), macOS 26.2 or later, and about 330 GiB of free SSD space for the 1.75-bit pack. Titus reports about **24 tokens per second** on an M5 Max MacBook Pro. There is also a CUDA path, but it needs four GPUs with at least 94 GB each or eight 80 GB cards.

The installer is a one-liner:

```bash
curl -fsSL https://raw.githubusercontent.com/jasontitus/dsv41-loop-eval/main/install_mac.sh | bash
```

My advice: download the script and read it before you run it, which is a good habit with any `curl | bash`. Once it is up, it serves an OpenAI-compatible endpoint at `http://127.0.0.1:11434/v1`, so tools like Cline or OpenCode can point at it, and the post shows how to connect Claude Code too.

## What I would check first

A few honest caveats before anyone builds on this:

- The test sets are small, 53 and 20 problems for the main results and 33 for the Mac comparison, and they are single runs at a fixed seed. Interesting, not proven.
- The gains are measured on coding only. Titus lists GPQA Diamond and AIME as next steps.
- His first 33-problem table compared engines that were not the same. He reran the main comparison on one stack, which I appreciate, but it is worth knowing.
- The GitHub repo does not show a license, so check with the author before using the adapter in anything commercial.
- This is a two-star repo from one developer. That is not a criticism. It is just a reminder that independent reproductions will tell us much more.

## Why this makes me hopeful

For years the story has been that better models need bigger budgets. This project tells a different, more encouraging story. One person, one GPU and under $50 of training produced an adapter that helps a 552B model reason more efficiently, and that brings a squeezed-down version on a laptop back up to the level of the full model on his tests.

If you have a big Mac, try it on a few problems from your own work and compare one pass against three. If you do not, the lesson still travels. Pick a small open model you already run, think about one behavior you would like to improve, and try a small adapter. You may be surprised how far a little fine-tuning can take you. And if you try either, I would love to hear how it goes.
