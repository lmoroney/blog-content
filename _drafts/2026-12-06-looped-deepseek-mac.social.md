# Social posts for 2026-12-06-looped-deepseek-mac

## X

One developer trained a 35M-parameter loop adapter for a 552B model for about $44 on one GPU. On his coding tests it lifts the 1.75-bit Mac build from 57.6% to 75.8%, matching full-precision stock. Fine-tuning on a budget is real.
https://laurencemoroney.com/2026/12/06/looped-deepseek-mac.html

## LinkedIn

This week's project made me grin. Developer Jason Titus left every weight of DeepSeek-V4.1-Flash, a 552B model, untouched and trained a tiny adapter that lets the middle of the model loop and think twice. Training cost about $44 on a single GPU.

A few takeaways:
- On his coding tests, the heavily compressed 1.75-bit Mac build went from 57.6% to 75.8%, matching the full-precision original, at about 24 tokens per second on an M5 Max.
- With one pass, the output is bit-for-bit identical to stock, so it is a safe add-on.
- The caveats are real: small test sets, coding only, and slower per token. Independent runs will tell us more.

If you have ever thought fine-tuning is only for big labs, this is your sign to try a small adapter on a model you already run. It's exactly what my book, Fine-Tuning AI, is all about.

https://laurencemoroney.com/2026/12/06/looped-deepseek-mac.html
