# Daily blog draft runbook

Blog folder: `$HOME/mnt/blog-content` in device_bash (on the Mac: `~/Documents/GitHub/blog-content`).
Read `VOICE.md` and `log.md` first.

## A. Daily draft run (scheduled)

1. **Pick the story.** Areas: (a) local-ai: small/local AI new model releases, (b) fine-tuning: fine-tuning AI, (c) ai-movies: AI in movie making, (d) scifi-tv: sci-fi and genre TV shows, (e) ai-sports: AI in sports. Do NOT rotate. Scan news from the last few days across all five areas and pick the single best story: genuinely new, well sourced, interesting to Laurence's readers, and not already covered in `_posts/`. Use `log.md` only to avoid repeating a story, not to pick the area. In the approval ping, say in one line why this story beat the other candidates.
2. **Research.** Web search for news from the last few days. Fetch and read the primary sources (vendor blogs, model cards, papers, official league/studio announcements, trade press like Variety/Deadline). Check `_posts/` titles and excerpts so you don't repeat a story already covered. Every number and claim in the post must come from a page you fetched in this run. Paraphrase; quotes under 15 words and at most one per source.
3. **Draft** in Laurence's voice per `VOICE.md`. Save to `_drafts/YYYY-MM-DD-<slug>.md`, where the date is the intended publish date (today).
4. **Image.** Write a scene prompt that fits the post, then run:
   `cd $HOME/mnt/blog-content && python3 _automation/generate_image.py "<prompt>" assets/<short-slug>-<mon>-<dd>.jpg`
   Then stage the image (device_stage_files) and look at it. Regenerate once if it has text, logos, faces or a copyrighted look. If the script says NO_KEY or API_ERROR, finish the draft without the image and say so in the ping.
5. **Social drafts.** Write two promo posts in the same voice (encouraging, plain, no em-dashes, no hype, no hashtag spam; at most 2 hashtags) and save them to `_drafts/YYYY-MM-DD-<slug>.social.md`:
   - **X (Twitter):** one post, 280 characters or fewer counting the link as 23. One concrete fact from the article plus why it matters, then the post URL.
   - **LinkedIn:** 2 to 4 short paragraphs: the hook in plain words, 2 or 3 takeaways, an encouraging line for readers, then the post URL.
   The post URL is `https://laurencemoroney.com/YYYY/MM/DD/<slug>.html` (permalink: date).
   If the article mentions one of Laurence's own projects (his films, books, courses, talks), mention it briefly in both social posts too, where it fits naturally. Keep the X post within its character limit; if it can't fit without crowding out the main story, put it in the LinkedIn post only and say so in the approval ping.
6. **Log** a row in `log.md` with status `awaiting approval`.
7. **Ping Laurence for approval** with SendUserMessage: title, area, excerpt, the full draft text, the exact X and LinkedIn post text, the list of sources, any claims you could not fully verify, and the image (send it with SendUserFile). Ask him to reply "approve" (which covers the article and both social posts exactly as shown), or with edits. He can also approve the article and skip social. Do not publish or deploy in this step.

## B. When Laurence approves (his reply in the same session)

1. Apply any edits he asked for. If edits are requested, show the changed parts and wait for approval again.
2. `mv _drafts/<file>.md _posts/<file>.md`, keeping the date in the file name and front matter as today's date.
3. Build and deploy: computer use cannot type into Terminal on macOS, and the Linux shell cannot build this site. Ask Laurence to run
   `~/Documents/GitHub/blog-content/_automation/deploy.sh`
   in his Terminal and tell you when it finishes (or paste any error). Never type passwords or tokens.
4. Verify: open the live site (laurencemoroney.com per _config.yml; if the post is not there, use the Hosting URL that firebase deploy prints), go straight to /YYYY/MM/DD/<slug>.html and /archive.html (the homepage does not list posts), and check that the page and image load. Only then report it as live, with the URL.
5. **Social posts**, only after step 4 confirms the post is live, and only with the exact text he approved (if he edited it, use his edited text; anything new needs a new yes). Use Claude in Chrome (load the chrome-browser skill first), in new tabs:
   Attach the post's header image to both. First stage it with device_stage_files (Mac path `~/Documents/GitHub/blog-content/assets/<image>.jpg`), copy the staged file into the session's starting folder (e.g. /home/claude), and upload it with the Chrome `file_upload` tool on the page's file input (find it with `find`/`read_page`; never click the upload button, which opens a native picker). Must be under 3.8 MB.
   - X: open https://x.com/compose/post, wait ~4s, then use `find` for the textbox "Post text" and click it BY REF. Take a screenshot and confirm the compose dialog is open with the cursor in it BEFORE typing (typing into the page triggers X keyboard shortcuts like like/repost/bookmark). Type the approved text. Upload the image with `file_upload` to the file-input inside the dialog (data-testid "fileInput", the one next to "Add photos or video"). Screenshot to check text + image, then click Post. Confirm on the profile and grab the /status/ link.
   - LinkedIn: open https://www.linkedin.com/feed/, click "Start a post" by ref, type the approved text. LinkedIn adds a link preview card, which hides the Media button: dismiss the preview card. Before clicking Media, run this in the page with javascript_tool so the click does not open the Mac file picker: patch `HTMLInputElement.prototype.click` (and `showPicker`) so that for `type=file` it appends the input to the page hidden and returns without opening a picker. Then click "Media" by ref, `find` the file-input, `file_upload` the image to it, click Next, check the full text and image with a screenshot, then Post and grab the "View post" link.
   If the image upload fails, stop before posting and ask whether to post text-only.
   Check each published post shows up on his profile and the link works, and report both post URLs. If Chrome isn't connected, a login or verification screen appears, or anything looks different from expected, stop and give him the approved text to paste himself. Never type passwords or codes.
6. Update the `log.md` row to `published`. Do not git commit or push unless he asks.
