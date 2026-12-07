---
title: "About 50 Examples: When Fine-Tuning Overtakes Prompting"
date: 2026-12-05
tags: ai
layout: article
excerpt: "A new paper from the University of Freiburg and colleagues tested 17 narrow tasks on three small Qwen3 models. Prompting with examples levelled off at around 25 to 50 of them, while LoRA fine-tuning kept improving and, on average, overtook every prompting strategy at about 50 labeled samples."
---
One of the questions I get asked most is a simple one: "Should I keep improving my prompt, or should I fine-tune?" Until now, my honest answer has usually started with "it depends." This week a new paper gave that question a number, and I love it. Testing small models on narrow tasks, the researchers found that on average you need only about **50 labeled examples** before fine-tuning beats every prompting strategy they tried. That's a number almost anyone can reach. It's also exactly what my book, [*Fine-Tuning AI*](https://t.co/ccMTtmviP1), is about: moving from the fragility of prompt engineering to owning expert models that run locally and privately, with hands-on chapters on preparing your data, PEFT and LoRA, and optimizing and serving the result. So I want to walk you through what the study found, where the answer changes, and a recipe you can try on your own task.

![A wooden desk with two neat stacks of index cards, one short and one tall, beside a laptop showing a softly glowing line chart that rises steadily, warm morning light](/assets/fine-tune-crossover-dec-05.jpg){: .align-center}

## What the researchers tested

The paper is ["When Does Fine-Tuning Overtake Prompting? An Accuracy and Cost Analysis of Small Language Models on Narrow Tasks"](https://arxiv.org/abs/2612.05231), by Urs Spiegelhalter, Jörg K.H. Franke and Frank Hutter, from the University of Freiburg, the Open-Sci Collective, LAION, the ELLIS Institute Tübingen and Prior Labs. It is a NeurIPS 2026 workshop paper, and the authors have published their [code, prompts, datasets and per-task results](https://github.com/automl/prompting-vs-finetuning-slm), which I really appreciate.

They define a narrow task as one where every input asks the model to do the same kind of thing, such as pulling dates out of invoices or turning a request into a structured API call. Their suite has **17 tasks in seven categories**: function calling, classification, text extraction, format following, text modification, code, and PII redaction. They ran three Qwen3 models (0.6B, 1.7B and the 4B Instruct model) with data budgets of 5, 10, 25, 50, 100 and 200 labeled samples, always scoring on the same held-out set of 300 test samples.

The contenders were:

- **In-context learning**, with three ways of choosing the examples: put them all in the prompt, pick the best subset with cross-validation, or retrieve the 10 most similar examples for each query.
- **LoRA fine-tuning** with Unsloth at rank 64, searching 27 combinations of learning rate, batch size and epochs for each task.
- **GEPA**, an automatic prompt optimizer that rewrites the instructions.

## What they found

**Prompting levels off early.** Whichever way they picked examples, in-context learning largely flattened out by **25 to 50 examples**. Putting every example in the prompt actually got worse with more data on the 0.6B and 1.7B models, as the context filled up. And on the 4B model, carefully choosing the best examples from a pool of 200 barely beat a random set of 10.

**Fine-tuning keeps climbing.** LoRA improved across the whole range on every model size. Averaged over the suite, by **50 labeled samples** it beat the best prompting strategy on every model size, and the crossover came earlier on the 0.6B and 1.7B models. Under LoRA, each model approached a ceiling of roughly 0.87 accuracy for 0.6B, 0.91 for 1.7B and 0.94 for 4B, and two to four times more training data could make up for stepping down one model size. As the authors put it, under LoRA "data availability dominates over model size."

**The cost story is about data, not traffic.** The authors priced everything on a single NVIDIA A6000 GPU at $1.09 an hour, assuming one task served with the LoRA adapter merged into the model. Allowing a 2-point accuracy tolerance, once about 50 labeled samples were available, LoRA became the cost-optimal choice whether the deployment handled 1,000 queries or 100,000. At high volume, a fine-tuned **1.7B model matched or beat the 4B model with all its examples in the prompt, at roughly a third of the cost**. Small, specialized and cheap: that's the future I keep hoping for.

GEPA was not competitive overall in their configuration. And on the two smaller models, stacking GEPA on top of a LoRA model made things worse, cutting accuracy by 7.5 to 21.3 points.

## Where the answer changes

This is the part I find most useful, because the 50-sample line is an average and the authors are clear that task type can move it or even reverse it:

- **Fine-tuning is essential for text modification and PII redaction.** On text modification at 200 samples, LoRA led the best non-LoRA method by **66.6 points** on the 0.6B model.
- **Format following favors prompting.** On the 1.7B model the best prompting strategy stayed ahead of LoRA at every budget, and on 4B GEPA matched or beat LoRA from 10 samples onward.
- **Classification and code are closer.** GEPA beat the example-based prompting strategies there on the smaller models. On classification LoRA still reached the highest accuracies, while on code the methods stayed comparable.
- **On the 4B model, be patient.** The authors' statistics show LoRA's lead over the best prompting strategy is only reliably above zero from 100 samples on 4B. At 50 samples, it was ahead on 11 of the 17 tasks.

They are also honest about the limits. It is one model family, 14 of the 17 tasks use template-like synthetic data that may favor fine-tuning, and they did not measure whether fine-tuning costs the model general capability. They also stress that their synthetic PII task does not show any method is ready for real sensitive data.

## A recipe you can try this week

Here is what I love most: the paper hands you a sensible starting point. Tuning hyperparameters per task helps most when data is scarce, but at 50 or more samples a **single fixed setting of 8 epochs, a learning rate of 1e-4 and a batch size of 2** landed within 1 to 4 points of the best per-task setting. So if you have a narrow task, try this:

1. **Collect and label around 100 to 200 examples**, and keep a separate test set that neither approach ever sees.
2. **Build your best prompt** with 10, 25 and 50 examples in context, and score each on the test set.
3. **Train a LoRA adapter** on a small model with 25, 50, 100 and 200 examples, starting from that fixed setting, and score on the same test set.
4. **Plot both lines** and see where they cross for your task.

If you are working on format-heavy outputs, give prompting a fair chance. If you are rewriting text or redacting fields, I would expect fine-tuning to pull ahead quickly.

## Why this makes me hopeful

For a long time, fine-tuning has felt like something reserved for big teams with big datasets. This paper points in a much friendlier direction. Fifty good examples is an afternoon of careful labeling. A 0.6B or 1.7B model is something you can train and run on hardware you already own. Put those together and you get a specialist model that is yours, runs privately, and can beat a cleverly engineered prompt on the job you actually care about, often for less money.

If you want a guide for that journey, from preparing your first dataset to LoRA, quantization and serving your model in production, that is exactly why I wrote [*Fine-Tuning AI*](https://t.co/ccMTtmviP1). And whether or not you pick it up, I hope you run the crossover test on one of your own tasks. I would love to hear where your lines cross.
