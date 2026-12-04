#!/usr/bin/env python3
"""Generate a blog header image with Nano Banana (Gemini API image models).

Usage:
  python3 _automation/generate_image.py "<prompt>" assets/<slug>-<mon>-<dd>.jpg

API key: GEMINI_API_KEY environment variable, or a line GEMINI_API_KEY=...
in blog-content/.env (that file is git-ignored and never served).
Model: GEMINI_IMAGE_MODEL env var overrides; otherwise tries the list below.
"""
import base64, io, os, sys, pathlib, requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODELS = ["gemini-nano-banana-2.1", "gemini-3.1-flash-image", "gemini-2.5-flash-image"]
STYLE = (" Editorial blog header illustration, warm natural light, clean modern composition, "
         "16:9 landscape. No text, no letters, no logos, no watermarks, no real people's faces, "
         "no recognizable copyrighted characters, costumes, ships or props.")

def load_key():
    k = os.environ.get("GEMINI_API_KEY")
    env = ROOT / ".env"
    if not k and env.exists():
        for line in env.read_text().splitlines():
            if line.strip().startswith("GEMINI_API_KEY="):
                k = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not k:
        sys.exit("NO_KEY: add GEMINI_API_KEY=... to blog-content/.env")
    return k

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    prompt, out = sys.argv[1] + STYLE, ROOT / sys.argv[2]
    key = load_key()
    models = [os.environ["GEMINI_IMAGE_MODEL"]] if os.environ.get("GEMINI_IMAGE_MODEL") else MODELS
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["IMAGE"],
                                 "imageConfig": {"aspectRatio": "16:9"}}}
    last = ""
    for m in models:
        r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                          headers={"x-goog-api-key": key, "Content-Type": "application/json"},
                          json=body, timeout=170)
        if r.status_code == 404:
            last = f"{m}: 404"; continue
        if r.status_code != 200:
            sys.exit(f"API_ERROR {m} {r.status_code}: {r.text[:400]}")
        for c in r.json().get("candidates", []):
            for p in c.get("content", {}).get("parts", []):
                d = p.get("inlineData") or p.get("inline_data")
                if d:
                    raw = base64.b64decode(d["data"])
                    out.parent.mkdir(parents=True, exist_ok=True)
                    try:
                        from PIL import Image
                        img = Image.open(io.BytesIO(raw)).convert("RGB")
                        if img.width > 1600:
                            img = img.resize((1600, round(img.height * 1600 / img.width)))
                        img.save(out, "JPEG", quality=85)
                    except ImportError:
                        out.write_bytes(raw)
                    print(f"OK {m} -> {out}")
                    return
        sys.exit(f"NO_IMAGE from {m}: {r.text[:400]}")
    sys.exit(f"NO_MODEL: {last}")

if __name__ == "__main__":
    main()
