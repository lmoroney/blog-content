---
title: "Apple's FastFrames: AI Video You Can Steer in Real Time"
date: 2026-12-09
tags: ai
layout: article
excerpt: "Apple researchers have released FastFrames, two video generation models at 1.3B and 14B parameters built for interactive use. The 1.3B model produces each new frame in about 36 milliseconds on a single B200 GPU, and Apple has published the code and model weights."
---
Most AI video today works like ordering a meal: you write a prompt, wait, and see what arrives. I have always found the more exciting idea to be video you can steer while it is being made, where you press a key and the camera moves right then, like walking through a world as it is imagined. This week Apple's FastFrames research, a pair of video models designed to respond in around 50 milliseconds, reached a wider audience. The code is on GitHub and the model weights are on Hugging Face. Let me walk you through what they built, the clever insight behind it, and what you would need to try it.

![A glowing monitor on a wooden desk at dusk showing a soft dreamlike valley landscape mid-transition, with a keyboard in front and two keys lit warm amber, and a coil of film strip and a cup of coffee beside it](/assets/fastframes-dec-09.jpg){: .align-center}

## What Apple released

The paper is [FastFrames: Video Generation at Interactive Latency](https://arxiv.org/abs/2611.23226), from Gene Chou, Vladlen Koltun and colleagues. It was first posted in mid-November, and Apple's [machine learning research site](https://machinelearning.apple.com/research/fastframes-video-generation) and [9to5Mac's coverage](https://9to5mac.com/2026/12/08/apples-experimental-ai-model-lets-users-interact-with-video-as-it-is-generated/) brought it to a wider audience this week. Chou did the work while at Apple and is now at Cornell.

There are two models:

- **FastFrames-S**, at **1.3 billion parameters**
- **FastFrames-L**, at **14 billion parameters**

Both are autoregressive video diffusion models, which means they build the video a piece at a time and can react to new input as they go. According to the [FastFrames-S model card](https://huggingface.co/apple/FastFrames-S), the small model is built on Wan2.1's 1.3B text-to-video model, uses just two diffusion steps, and outputs 832 by 480 video at 16 frames per second.

## The insight: look at the whole pipeline

This is the part I love, because it is a lesson for anyone optimizing AI systems. When people try to make video models faster, they usually focus on the big diffusion network. The FastFrames team profiled the whole pipeline instead, and found that two parts usually treated as fixed overhead, decoding the frames back into pixels and updating the model's memory cache, took **more than half** of the total time.

So they replaced those parts with lightweight alternatives. The [GitHub README](https://github.com/apple-aiml-research/ml-fastframes) shows the result for the small model: the pixel decoder now takes under a millisecond, and a full step comes in at about 35 milliseconds.

The headline numbers from the paper:

- FastFrames-S produces a frame in **36 milliseconds** on a single NVIDIA B200 GPU, about 28 responses per second. The authors say it matches the quality of a leading model that is nearly 8 times slower.
- FastFrames-L takes 45 milliseconds on a node of eight B200 GPUs. 9to5Mac reports that on a single B200 it takes 158 milliseconds, so the big model needs serious hardware to feel instant.

Why 50 milliseconds? 9to5Mac explains that research suggests people start to notice delay at around 50 to 60 milliseconds. Get below that, and the response should feel immediate.

## Steering a world with your keyboard

The most fun demo applies FastFrames to LingBot, an existing model where you move a camera through a generated world with the keyboard. According to 9to5Mac, the delay between pressing a key and seeing the camera move dropped from **827 milliseconds to 52**. That is the difference between a slideshow and something that feels like a game.

9to5Mac also reports a blind test against the original LingBot. 72% of participants found the FastFrames version more responsive, against 9% who preferred the original. On photorealism, most people saw no difference, and slightly more preferred the original. I appreciate that honesty. Speed came with a small cost in looks for some viewers, and the published results show it.

For filmmakers, this is where my imagination goes. Imagine scouting a location that doesn't exist yet, or blocking out a camera move by actually flying it, before anyone builds a set. That is my speculation, not a claim from Apple, but tools like this are the first step toward it.

## Trying it yourself

The release is research code, and the requirements are clear in the README: Linux on x86-64, an NVIDIA GPU, and a driver that supports CUDA 12.8. There is no Mac support yet, and the authors list running interactive video models on-device as future work. The README doesn't give a memory requirement, so start with the small model.

Once you have downloaded the checkpoints using the repository's guide, generating a clip looks like this:

```bash
uv sync
uv run python scripts/generate.py --model ff-s --checkpoint-dir checkpoints \
  --prompt "a corgi running along a beach at sunset" --seed 0 --output outputs/corgi.mp4
```

There is also an interactive LingBot demo that runs in your browser on localhost.

## What I would check first

- **The license.** The code is under the Apple Sample Code License, the model is listed under Apple's own model license on Hugging Face, and the LingBot parts carry a non-commercial CC BY-NC-SA 4.0 license. Read those before you build anything commercial.
- **The speed figures are on B200s.** These are top-end data center GPUs. Your own card will likely be slower, so measure before you promise anyone real time.
- **480p is the ceiling for now.** The authors name higher resolution and better long-term consistency as open problems.
- **The quality claims are the authors' own,** measured against models they chose. Independent comparisons will tell us more.

## Why this makes me hopeful

For a long time, generating video felt like rendering: submit a job and wait. FastFrames shows that with careful engineering, a 1.3B model can respond quickly enough to feel alive. And the lesson behind it applies to all of us: profile everything, because the slow part is often not where you expect.

If you have a Linux box with a recent NVIDIA card, clone the repo this week and try the LingBot demo. Press a key, watch the world move, and think about what you could make if every video tool felt this responsive. I would love to hear what you build.
