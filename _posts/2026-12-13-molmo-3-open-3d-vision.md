---
title: "Molmo 3: Small Open Vision Models That Understand Depth and 3D Space"
date: 2026-12-13
tags: ai
layout: article
excerpt: "Ai2 has released Molmo 3, open-weight 4B and 8B vision-language models that estimate depth, surface orientation and 3D object positions. On Ai2's Depth-Eval the 8B model scores 83.0 against 62.0 for Gemini 4 Argon, and the model card asks for a 16 GB GPU for the 4B and 24 GB for the 8B."
---
I spend a lot of time thinking about what it takes for a model to be useful in the physical world, and one thing keeps coming up: understanding where things are. Most vision models can tell you there is a mug on the table. Far fewer can tell you how far away it is, which way its surface faces, or where to grab it. Ai2's new Molmo 3 family takes that problem on directly, in models small enough to run on a single workstation GPU. Let me walk you through what was released, what the numbers say, where the caveats are, and how you could try it this week.

![A small robot arm on a wooden workbench in warm evening light, reaching toward a ceramic mug, with soft glowing depth contour lines and faint 3D grid points hovering over the objects](/assets/molmo3-3d-dec-13.jpg){: .align-center}

## What Ai2 released

According to [Ai2's announcement](https://allenai.org/blog/molmo3), published on December 3 as the last of four releases in its "Beyond the Model" week, Molmo 3 comes in two sizes, **4B and 8B**. Both checkpoints are in the [Molmo 3 collection on Hugging Face](https://huggingface.co/collections/allenai/molmo3), and the [8B model card](https://huggingface.co/allenai/Molmo3-8B) lists an Apache 2.0 license with research and education as the intended use.

Molmo 3 builds on Molmo 2's image and video understanding and adds a set of spatial skills:

- **Depth and distance**: estimating how far away an object or a point is.
- **Surface normals**: working out which way a surface is facing.
- **Multi-view pointing**: finding the same point across different camera views, and noticing when it is hidden.
- **Grounding in 3D**: finding objects from a plain-language description and returning points, segmentation masks or 3D bounding boxes, with segmentation built into the model.

One detail I liked is a confidence threshold, so you can ask the model to say "no match" instead of forcing an answer. Ai2's example is lovely in its simplicity: show it photos of a kettle and it can show where to grip it and which way to move it.

## What the numbers say

All of these come from Ai2's own evaluations, so read them as the lab's claims until others reproduce them.

On Ai2's Depth-Eval, the 8B model scores **83.0**, against 62.0 for Gemini 4 Argon. The 4B model scores 83.6, which tells you size is not doing all the work here. On distance estimation, the 8B reaches 76.0% against 58.3% for Gemini 4 Argon. The biggest gap is on 3D multi-view pointing, where the 8B scores 66.6 and GPT-6 Astra scores 12.3.

For spatial reasoning, the 4B model averages **64.5** across seven benchmarks, ahead of the much larger Qwen3.8-27B at 55.1. Ai2 sums up the general picture this way: "these gains come without a broad decline in general visual understanding."

What I appreciate is that the announcement shows where Molmo 3 does not win:

- Gemini 4 Argon is ahead on PixMoPoints-Eval2 (89.0 against 86.8), on segmentation (69.5 against 68.7 mIoU) and on CrossPoint correspondence (92.2% against 90.1%).
- On the SACo/Gold segmentation test, SAM 3 scores 92.2 mIoU against 84.0 for Molmo 3 8B, partly because SAM 3 is better at knowing when not to return a mask.
- Long-video understanding dips a little compared with Molmo 2.

A model that tells you where it loses is a model whose wins I find easier to trust.

## Why this matters for robots

Ai2 says the work is motivated by robotics, augmented reality and 3D reconstruction, and it tested the 4B model as the backbone of a vision-language-action model. On the LIBERO benchmark it matched Qwen at 98.2%. On the harder RoboTwin 2.0 Hard set it scored **28.7%**, against 16.3% for Qwen3.5-4B.

Two things are worth keeping in mind. These are simulation benchmarks, and the model card is clear that Molmo 3 is out of scope for directly predicting robot actions. It is a perception and reasoning model you build on, which is exactly the piece that small robot projects have been missing. If you have read my earlier post on [robot brains for builders](/2026/10/23/robot-brains-for-builders.html), this is the kind of open component I hoped would arrive.

## Open, with a few pieces still to come

Ai2's announcement describes Molmo 3 as open weights, data and code, including 11 new datasets such as DepthPoints, NormPoints and MultiViewPoints, plus a tech report, an interactive explainer and a demo of the 8B model on the Ai2 Playground. When I checked, the weights and the model and processor code were available, along with a vLLM implementation that supports the pointing and segmentation heads. The [training repository](https://github.com/allenai/molmo3) still said "Code coming soon", and the model card described the new datasets as ones Ai2 will release. As [Unite.AI](https://www.unite.ai/ai2-releases-open-weight-molmo-3-for-3d-vision-and-spatial-reasoning/) put it, the open release is not complete yet.

There is also a licensing detail to read carefully. The weights are Apache 2.0, but the model card warns that some of the training datasets carry academic, non-commercial restrictions. If you plan to ship something, check those sources first.

The model card is also honest about limits: 3D accuracy is better indoors, unusual lenses like panoramas hurt it, masks are not pixel-precise, and it is weaker on complex step-by-step reasoning. It also flags misuse risks such as tracking people without their consent.

## Try it this week

The model card recommends at least **16 GB of GPU memory for the 4B** and **24 GB for the 8B**, with more for long videos or many images. It needs `transformers` 5.2 or later, and loading it looks like this:

```python
import torch
from transformers import AutoModelForImageTextToText, AutoProcessor

model_id = "allenai/Molmo3-8B"
processor = AutoProcessor.from_pretrained(model_id, trust_remote_code=True)
model = AutoModelForImageTextToText.from_pretrained(
    model_id, trust_remote_code=True, dtype=torch.bfloat16).cuda().eval()
```

The card's full example adds a small `generate` helper that decodes the points and masks along with the text. It also links to community quantizations for llama.cpp, Ollama and LM Studio, though Ai2 does not document a quantized path itself, so test those against the full model before you rely on them.

Here is my encouragement. Take a photo of your own desk, ask Molmo 3 how far away your coffee cup is and where you would grab it, and compare the answer with a tape measure. If you have a small robot arm, try it as the eyes for a pick-and-place experiment. If you don't have a GPU, the Ai2 Playground lets you try the 8B model in your browser. Spatial understanding in a 4B model with open weights is a real gift to builders, and I can't wait to see what you make with it.

## Read the sources

- **Ai2:** [Molmo 3 announcement](https://allenai.org/blog/molmo3)
- **Hugging Face:** [Molmo 3 collection](https://huggingface.co/collections/allenai/molmo3) and [Molmo3-8B model card](https://huggingface.co/allenai/Molmo3-8B)
- **GitHub:** [allenai/molmo3](https://github.com/allenai/molmo3)
- **Unite.AI:** [Ai2 Releases Open-Weight Molmo 3 for 3D Vision and Spatial Reasoning](https://www.unite.ai/ai2-releases-open-weight-molmo-3-for-3d-vision-and-spatial-reasoning/)
