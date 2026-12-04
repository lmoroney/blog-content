## X
OpenAI stops new self-serve fine-tuning jobs on Dec 15. LangChain just fine-tuned an open model on its own traces to near GPT-6.1 Sol quality at 83% lower cost. The open path is ready.

My post: https://laurencemoroney.com/2026/12/03/fine-tuning-open-path.html
My book, Fine-Tuning AI: https://t.co/ccMTtmviP1

## LinkedIn
If you fine-tune on OpenAI, put December 15 on your calendar. From that day no organization can create new self-serve fine-tuning jobs, and fine-tunes of several GPT-4o and GPT-4.1 snapshots follow their base models into retirement on January 14.

The same week, LangChain shared a great write-up on fine-tuning GLM 5.3 Flash, an open model, on tasks built from their own production traces. On a deliberately hard held-out benchmark it scored 0.735, close to GPT-6.1 Sol's 0.748, at 83% lower cost. It's now their main production model.

My favorite part is how honest they are about what didn't work. Supervised fine-tuning made the model slow and tool-happy, and answer-only DPO won.

If December 15 affects you, export your data, write down the evals you trust, and try one small fine-tune on an open model. Once you can do it yourself, nobody can close that window on you.

Read the full post: https://laurencemoroney.com/2026/12/03/fine-tuning-open-path.html

And if you want to go deeper, this is exactly what my book, Fine-Tuning AI, is about: moving from prompt engineering to owning expert models that run locally and privately. You can find it here: https://t.co/ccMTtmviP1
