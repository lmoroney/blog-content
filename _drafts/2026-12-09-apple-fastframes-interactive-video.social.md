# Social posts for 2026-12-09-apple-fastframes-interactive-video

## X

Apple researchers released FastFrames, video models you can steer as they generate. The 1.3B model makes a frame in about 36 ms on one B200 GPU, and a keyboard-driven world demo dropped its lag from 827 ms to 52 ms. Code and weights are out. https://laurencemoroney.com/2026/12/09/apple-fastframes-interactive-video.html

## LinkedIn

What if AI video responded the moment you pressed a key? Apple researchers have released FastFrames, two video generation models at 1.3B and 14B parameters, built to react in around 50 milliseconds, with code on GitHub and weights on Hugging Face.

A few things stood out to me:
- The team profiled the whole pipeline and found frame decoding and cache updates took more than half the time. Replacing them with lightweight parts got the 1.3B model to about 36 ms per frame on a single B200 GPU.
- In a keyboard-driven world demo, the delay from key press to camera movement reportedly dropped from 827 ms to 52 ms.
- It is research code for Linux and NVIDIA GPUs at 480p, with no Mac support yet, so check the license before building anything commercial.

The lesson travels well beyond video: profile everything, because the slow part is often not where you expect. If you have a recent NVIDIA card, try the demo this week and imagine what responsive video tools could mean for storytelling.

https://laurencemoroney.com/2026/12/09/apple-fastframes-interactive-video.html
