# Social posts for 2026-12-07-mistral-crashtral-fine-tuning

## X

Mistral's Crashtral predicts car crash deformation in seconds instead of hours. My favorite part: it adapted to an unseen truck with 44 simulations instead of 108. The fine-tuning recipe works in physics too.
https://laurencemoroney.com/2026/12/07/mistral-crashtral-fine-tuning.html

## LinkedIn

I love it when an idea from language models turns up somewhere new. Mistral's Crashtral is a physics foundation model, up to 1.5B parameters, pretrained on 40,000 full-vehicle crash simulations. Mistral says it predicts frontal-impact deformation in seconds, where a detailed simulation can take hours.

A few takeaways:
- Fine-tuning pays off: on an unseen truck it reached target accuracy with 44 simulations instead of 108, and on finer meshes the paper reports 18 times fewer simulations than training from scratch.
- One 1.5B generalist beat eight vehicle-specific specialists at equal compute.
- It is a screening tool, not a replacement for crash tests, and the numbers are Mistral's own. Open weights are planned for January 2027.

Pretrain broadly, then fine-tune with a small, careful dataset. That journey is what my book, Fine-Tuning AI, is all about, and it's encouraging to see it work far beyond text.

https://laurencemoroney.com/2026/12/07/mistral-crashtral-fine-tuning.html
