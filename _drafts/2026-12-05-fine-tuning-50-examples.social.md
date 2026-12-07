# Social drafts for 2026-12-05-fine-tuning-50-examples

## X (Twitter)

New paper: on 17 narrow tasks with small Qwen3 models, prompting plateaued at 25 to 50 examples while LoRA kept improving. At about 50 labeled samples, fine-tuning beat every prompting strategy.

My post: https://laurencemoroney.com/2026/12/05/fine-tuning-50-examples.html
My book, Fine-Tuning AI: https://t.co/ccMTtmviP1

## LinkedIn

"Should I keep improving my prompt, or should I fine-tune?" A new paper just gave that question a number: about 50 labeled examples.

Urs Spiegelhalter, Jörg Franke and Frank Hutter tested 17 narrow tasks on three small Qwen3 models (0.6B, 1.7B and 4B). What stood out to me:
• In-context learning largely levelled off at 25 to 50 examples, whichever way the examples were chosen.
• LoRA fine-tuning kept improving all the way to 200 samples, and overtook every prompting strategy at about 50 on average, even sooner on the smallest models.
• Their cost model says how much labeled data you have, more than how much traffic you serve, decides which approach is cheapest.

The honest caveat: it's an average, and the authors note the task type can shift or even reverse the crossover. So run the test on your own task. Label 100 to 200 examples, compare prompting and LoRA on the same held-out set, and see where your lines cross.

If you want a guide for that journey, from your first dataset to LoRA, quantization and serving, that is exactly what my book, Fine-Tuning AI, is about. You can find it here: https://t.co/ccMTtmviP1

https://laurencemoroney.com/2026/12/05/fine-tuning-50-examples.html
