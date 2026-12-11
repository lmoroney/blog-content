# Social posts for 2026-12-10-atlantic-models-that-say-i-dont-know

## X

Krummholz AI's Atlantic Lite 4B is a 2.7 GB open model fine-tuned with LoRA to search before it guesses and say "I don't know." On the company's 832-question test, confidently wrong answers fell from 14 to 1. Total GPU and storage bill so far: $1,312. https://laurencemoroney.com/2026/12/10/atlantic-models-that-say-i-dont-know.html

## LinkedIn

Teaching a model to say "I don't know" sounds like a job for a big lab. This week a small team in Belfast, Maine, showed it doesn't have to be.

Krummholz AI released Atlantic 27B 1.0 and Atlantic Lite 4B 1.0, open weights under Apache 2.0, fine-tuned to search before they guess and to abstain when they can't verify an answer.

A few things stood out to me:
- It's approachable technique: LoRA adapters trained with SFT, then DPO, with other open models writing data and judging replies. The company puts its total GPU and storage spend at $1,312.
- On its own 832-question gate, the 4B model's confidently wrong answers fell from 14 to 1. The 27B gave none.
- The model cards are refreshingly candid: without its search kit, the 27B got 31% of a SimpleQA sample wrong, and the small model needs a safety filter.

These are the company's own tests, so try it on your own questions, with and without search. If you want to shape a model like this yourself, that's exactly what my book Fine-Tuning AI is about.

https://laurencemoroney.com/2026/12/10/atlantic-models-that-say-i-dont-know.html
