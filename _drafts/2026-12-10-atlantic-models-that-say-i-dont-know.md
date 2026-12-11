---
title: "Atlantic 1.0: Small Open Models Fine-Tuned to Say \"I Don't Know\""
date: 2026-12-10
tags: ai
layout: article
excerpt: "Krummholz AI, a small team in Belfast, Maine, has released Atlantic 27B 1.0 and Atlantic Lite 4B 1.0 under Apache 2.0. Both are LoRA fine-tunes trained to search before they guess and to abstain when they can't verify an answer. On the company's 832-question gate, the 4B model's confidently wrong answers fell from 14 to 1."
---
I've always thought the most useful thing a model can say is "I don't know." It's also one of the hardest things to teach. This week a small company in Belfast, Maine, called Krummholz AI released two open models built around exactly that idea, and it's a story I really want to share with you. Atlantic 27B 1.0 and Atlantic Lite 4B 1.0 are fine-tunes of open base models, trained to look things up, show where they found the answer, and abstain when the record isn't there. What makes it inspiring to me is how small the effort was, and how openly they've documented it. So let's look at what they built, what their numbers do and don't show, and how you can try it on your own machine.

![A wooden desk at dusk by a window overlooking a pine-lined coast, with a laptop showing a softly glowing diagram, an open notebook, a brass compass and stacks of blank index cards under a warm desk lamp](/assets/atlantic-abstain-dec-10.jpg){: .align-center}

## What Krummholz released

On December 7, Krummholz published [release notes for Atlantic 1.0](http://krummholz.ai/field-notes/atlantic-1-0/), with both models available as open weights under Apache 2.0 on Hugging Face. The goal is set out plainly in the notes: when a model can't know something from memory, it should look it up, and "say 'I don't know' when the record isn't there."

There are two models:

- **[Atlantic 27B 1.0](https://huggingface.co/krummholz-ai/Atlantic-27B-1.0)**, the flagship, post-trained from Qwen3.8-27B. The 4-bit Q4_K_M file is 16.74 GB, so you'll want a decent graphics card.
- **[Atlantic Lite 4B 1.0](https://huggingface.co/krummholz-ai/Atlantic-Lite-4B-1.0)**, the small model aimed at phones and laptops. Its Q4_K_M file is just **2.74 GB**, plus a 0.67 GB vision projector if you want image input.

Both read text and images. Both repositories also ship what Krummholz calls a search kit: the system prompt the model was trained with, a tool contract, and a small runner that lets the model search the web, open pages and read from a bundled library. Web search works out of the box with no key, using Wikipedia search plus a bundled site index, and you can add a Brave Search key if you have one.

## How they fine-tuned for honesty

This is the part I find most exciting as a builder, because it's all standard, approachable technique. According to the 27B model card, the 1.0 release was an **SFT LoRA at rank 8**, followed by a **DPO LoRA** trained on top of it. The Lite card describes a chain of LoRA adapters, each merged into the last, ending with SFT, DPO and a safety pass.

The data is a nice example of using other open models as teachers and judges. Supervised rows were written by OLMo 3.1 32B Instruct. For the preference stage, the model's own replies were graded by the HarmBench classifier and by Gemma 3 27B acting as a judge. Earlier generations in the lineage also drew on NVIDIA's OpenMathReasoning and OpenCodeReasoning data.

And the cost? The release notes put the total GPU time and storage for every model they've trained so far, since their first training pod on October 26, at **$1,312**. That isn't a lab budget. That's something a small team, or a determined individual, can do.

## What the numbers show, and what I'd check

Krummholz runs every release through what it calls a gate: 832 held-out questions, scored for correct answers, justified abstentions, confidently wrong answers and unnecessary refusals. On that gate:

- **Atlantic Lite 4B 1.0** gave 772 correct answers or justified abstentions, up from 645 for the Lite version it replaces. Confidently wrong answers fell from **14 to 1**, and unwarranted abstentions dropped from 74 to 13.
- **Atlantic 27B 1.0** gave **zero confidently wrong answers**, with 19 unwarranted abstentions, up from 3 in its previous version. That's the classic trade-off: teach a model to hold back, and sometimes it holds back when it didn't need to.

These are the company's own tests on its own question set, so I'd treat them as a promising signal rather than a proven result. Krummholz says as much itself: its target of under 1% wrong answers is described as "a target," not a measured outcome. What I really appreciate is how much the model cards volunteer that most launch pages don't:

- **Search matters.** Without the search kit, the 27B answered only 13.4% of a 500-question SimpleQA sample correctly and 31.0% incorrectly. The honest behavior depends on giving it tools. If you load the GGUF into a plain chat app, you get the weights alone.
- **Safety needs a wrapper on the small model.** On its own, Lite gave harmful replies to 10 of 300 HarmBench prompts, and Krummholz recommends running it behind its harness or an equivalent filter.
- **The phone claim isn't tested yet for 1.0.** An earlier Lite version ran on a Galaxy S26, but the card says the 1.0 build hasn't had its own phone test. On the team's 4-core CPU test machine, a question takes about 1 to 5 minutes.
- **The release call was a judgment call.** The Lite card notes that some gate checks read FAIL, and that the team chose to ship over a rule-based recommendation to keep the earlier build.

On standard benchmarks the 27B reports 82.5% on HMMT November 2026, a contest the company says postdates its training data, and 96.2% on MATH-500. Lite reports 94.8% on ARC-Challenge and 64.0% on a 980-question MMLU-Pro sample. Before I leaned on any of these, I'd run the gate idea on my own questions, with and without search.

## Try it this week

The quickest way in is the Lite model through Ollama:

```bash
ollama run hf.co/krummholz-ai/Atlantic-Lite-4B-1.0:Q4_K_M
```

That gives you the raw weights, which is a great baseline. Then follow the model card to set up llama.cpp and the search kit in a second terminal, and ask the same questions again. Here's a little experiment I'd love you to try:

1. **Write 20 questions about your own world**: your codebase, your team's docs, your town. Include a few that have no answer anywhere.
2. **Ask them with the plain weights**, and count the confident answers that are wrong.
3. **Ask them again with the search kit running**, and count again, along with how often it says it doesn't know.
4. **Note the over-cautious answers too.** An "I don't know" on something easy is a cost, and you'll want to see it.

That one afternoon will teach you more about abstention than any leaderboard.

## Why this makes me hopeful

For a long time, the conversation about hallucination has felt like something only the biggest labs could address. Atlantic points somewhere much friendlier. A small team took open base models, used LoRA adapters with SFT and DPO, borrowed other open models as writers and judges, and spent about $1,300 in total to push a 4B model toward honesty. Then they published the weak spots alongside the wins.

That's exactly the kind of work I wrote [*Fine-Tuning AI*](https://t.co/ccMTtmviP1) to help people do: taking an open model and shaping its behavior for the job you care about, from preparing your data to LoRA and preference tuning, and serving the result locally. Whether or not you pick up the book, I hope you'll try teaching a small model when to say "I don't know." It's one of the most valuable things you can give it.
