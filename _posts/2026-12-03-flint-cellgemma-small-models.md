---
title: "Two Small Models Worth Your Desk This Week: Flint 1.1 and CellGemma"
date: 2026-12-03
tags: ai
layout: article
excerpt: "Recursive's Flint 1.1 brings a 40B mixture-of-experts coding agent with about 2.5B active parameters to Ollama, and Google DeepMind's CellGemma puts a cell-response model on a single workstation GPU. Both are Apache 2.0."
---
Some weeks the most exciting releases are the giant ones. This week, the two that made me smile were small. On December 1, Google DeepMind released CellGemma, an open model that predicts how human cells respond to treatments, built to run on one workstation GPU. A day later, Recursive shipped Flint 1.1, an update to its open coding-agent model that you can pull straight into Ollama. One is for code and one is for cells, but they tell the same encouraging story: serious work is moving onto hardware you can actually own.

![A compact workstation on a warm desk with a glowing code window on one side and a softly lit cell diagram on the other](/assets/flint-cellgemma-dec-03.jpg){: .align-center}

## Flint 1.1: a coding agent that calls tools more reliably

Flint is Recursive's mixture-of-experts model for coding agents. The [Hugging Face model card](https://huggingface.co/RecursiveSI/flint-v1.1) describes it as 39.8 billion parameters in total, with about **2.5 billion active per token**. That active count is what makes it feel light when it runs. It has a 262,144-token context window and ships under Apache 2.0.

Version 1.1 uses the same pretrained base as the first Flint, with new post-training. The focus is tool calling, which is exactly where small agent models tend to stumble. Recursive says tool-call errors dropped sharply across six coding harnesses, with solve rates between 91.0% and 93.5% and unexecutable tool calls at or below 0.4%.

The [Ollama library page](https://ollama.com/library/flint-1.1) lays out the before and after from Recursive's own evaluations:

- **Terminal-Bench 2.1:** 54.9 to 64.5
- **SWE-bench Verified:** 74.2 to 76.6
- **MCP-Atlas (filtered):** 44.2 to 66.8
- **Claude Code task completion:** 67% to 93.5%

These are vendor numbers, measured on Recursive's harnesses and settings, so treat them as a strong hint and run your own repo tasks before you trust them. The MCP-Atlas figure also uses a filtered subset of 407 of 500 tasks, which is worth knowing when you compare it with other models.

The part I like most is the quantization result. Recursive reports that at 4 bits the solve rate drops only **1.2 points**, compared with 3.4 points for Flint 1.0. That matters for local work, because the 4-bit download is the one most of us will actually run.

## Running Flint on your own machine

The Ollama tags make this easy. The default and 4-bit tags are about 24 GB, and the full-precision BF16 tags are about 80 GB. There is also an NVFP4 tag for MLX on Apple Silicon.

```shell
ollama run flint-1.1
```

If you want to try it as the brain behind Claude Code, Ollama lists a launcher for that too:

```shell
ollama launch claude --model flint-1.1
```

Recursive recommends temperature 1.0, top-p 0.95, top-k 20, and an output budget of at least 32K tokens for hard problems, because the model decides for itself when to reason. Its card is also honest about the limits. Long reasoning can add latency, a big context window is not a promise of even accuracy across it, and a tidy tool-call format does not stop a model from choosing a bad action. Give your agent sensible permissions, and review what it changes.

## CellGemma: a biology model on one GPU

CellGemma comes from a very different world, and I think it deserves attention from developers anyway. Google DeepMind's [announcement](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) describes an open foundation model that predicts how human cells respond to small-molecule drugs, cytokines, CRISPR gene edits, and treatments seen in patient tumor data. It is built on the Gemma 4 E4B architecture and is about one-sixth the size of Google's 27B cell model from last year.

Google says CellGemma was trained on more than **564 million cell states**, and that each of nearly 20,000 human genes gets its own token. On Google's benchmark suite, it is described as the only model in the study to beat a simple population average across all 32 evaluations, capturing nearly 50% more true biological signal than that average. The comparison models are not named in the post, so I would read the paper before leaning on that claim.

The lab story is the inspiring part. Researchers ran over a million simulations, screening nearly 20,000 genes and 15,000 drugs, looking for ways to make thyroid cancer cells show more of a target called GPNMB. Several of the drugs it flagged did increase GPNMB in the lab, and CAR T cells then cleared tumor cells they could not clear alone. Google calls this a laboratory proof of concept, and that is the right framing. It is one target in one cell context, and a long way from a clinic.

The [weights are on Hugging Face](https://huggingface.co/google/cellgemma-e4b) under Apache 2.0, with demos in Colab and Google AI Studio.

## Why small matters

Put these two side by side and the pattern is hard to miss. A coding agent with 2.5 billion active parameters that keeps its accuracy at 4 bits. A cell-response model small enough that a lab can run virtual screens on one workstation instead of renting a cluster. In both cases the work gets cheaper, more private, and easier to experiment with.

That is the part I want you to take away. You do not need a data center to build something meaningful this week. Pull Flint and point it at a small repo you know well, then watch how it handles your tests. If you are anywhere near biology, open the CellGemma Colab and see what a virtual screen looks like. And if you are just curious about how these models are built, both cards are well worth a read. Small models keep getting more capable, and they are ready for you to try.
