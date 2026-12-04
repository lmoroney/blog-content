# Laurence's blog voice

Derived from the October 2026 posts in `_posts/`. Read 2 or 3 recent posts in the same area before drafting, and match them.

## Tone
- Encouraging more than engaging. Informing and inspiring. The reader should leave feeling "I could try this" or "this is worth watching", not hyped or scared.
- First person, warm, plain. "I love the moment when...", "I want to share it with you", "I keep coming back to...". Speaks to developers and builders as peers.
- Honest about uncertainty. Separates vendor claims from verified facts ("the company says", "on NVIDIA's own harness"). Says what he would check before trusting a number. Treats small samples as interesting, not proven.
- Fair and accurate with terms (e.g. calls out when something labelled "AI" is really ball tracking).
- No hype words, no clickbait. No em-dashes. Avoid "not X, but Y" constructions. Short, clear sentences.

## Shape
- Front matter, exactly:
  ```
  ---
  title: "Title Case, Specific and Calm"
  date: YYYY-MM-DD
  tags: ai            # local AI, fine-tuning, AI in sports -> ai ; AI in movies, sci-fi/genre TV -> media
  layout: article
  excerpt: "One or two sentences with the concrete facts of the story."
  ---
  ```
- Opening paragraph (3 to 5 sentences): what happened, why he cares, what the post will do.
- Header image right after the opening paragraph:
  `![Descriptive alt text](/assets/<short-slug>-<mon>-<dd>.jpg){: .align-center}` (mon = lowercase 3-letter month, e.g. dec-04)
- 3 to 5 `##` sections with specific, plain headings. Inline links to primary sources on the first mention. Bold the one or two key numbers. Code blocks when there is something to run.
- Close with an encouraging section: what a reader can try this week, what to watch next, or why the trend is hopeful.
- Length: roughly 800 to 1,300 words.

## Images (Nano Banana)
- Editorial still-life or scene: desks, devices, film strips, stadium light, glowing diagrams. Warm light.
- No text in images, no logos, no real people's faces, no copyrighted characters, ships, costumes or props (important for sci-fi TV posts).
