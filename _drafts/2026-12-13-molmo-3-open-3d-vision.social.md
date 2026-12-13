# Social posts for 2026-12-13-molmo-3-open-3d-vision

## X

Ai2's Molmo 3 is an open 4B/8B vision model that estimates depth, surface angles and 3D positions. On Ai2's own Depth-Eval the 8B scores 83.0 vs 62.0 for Gemini 4 Argon, and the 4B wants a 16 GB GPU. Promising eyes for small robot projects.
https://laurencemoroney.com/2026/12/13/molmo-3-open-3d-vision.html

## LinkedIn

Most vision models can tell you there's a mug on the table. Ai2's new Molmo 3 can also estimate how far away it is, which way its surfaces face, and where you might grab it, in open-weight models at 4B and 8B parameters.

A few takeaways:
- On Ai2's own Depth-Eval, the 8B model scores 83.0 against 62.0 for Gemini 4 Argon, and the 4B averages 64.5 across seven spatial-reasoning benchmarks, ahead of Qwen3.8-27B at 55.1.
- The model card asks for a 16 GB GPU for the 4B and 24 GB for the 8B, so this is workstation territory, not data center.
- The weights are Apache 2.0, but some training data carries non-commercial terms, and the training code and new datasets were still marked as coming soon when I checked.

If you build robots, AR or 3D tools, try it on a photo of your own desk this week and check its answers with a tape measure. Spatial understanding in a small open model is a real gift to builders.

https://laurencemoroney.com/2026/12/13/molmo-3-open-3d-vision.html
