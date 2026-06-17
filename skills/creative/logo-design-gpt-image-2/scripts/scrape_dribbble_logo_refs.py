#!/usr/bin/env python3
"""Build a reference-only Dribbble logo moodboard.

Uses DuckDuckGo image search constrained to dribbble.com/shots, then downloads
cdn.dribbble.com image assets into a local directory with metadata, README,
HTML gallery, and contact sheet.

Copyright remains with original Dribbble creators. Use as inspiration/reference
only; do not copy, redistribute, or submit the downloaded assets as original work.
"""
import json
import re
import time
from pathlib import Path
from urllib.parse import urlparse

import requests

OUT = Path.cwd() / "dribbble-top-logos"
IMG_DIR = OUT / "images"
OUT.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)

QUERIES = [
    'site:dribbble.com/shots popular logo design Dribbble',
    'site:dribbble.com/shots "most popular dribbble" "logo"',
    'site:dribbble.com/shots "top logos" "Dribbble"',
    'site:dribbble.com/shots "Logo Design" "on Dribbble" popular',
    'site:dribbble.com/shots "branding" "logo" "Dribbble" "popular"',
]

session = requests.Session()
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
}


def ddg_vqd(query: str) -> str | None:
    r = session.get("https://duckduckgo.com/", params={"q": query}, headers=HEADERS, timeout=30)
    r.raise_for_status()
    for pat in [r"vqd=([\d-]+)&", r'vqd="([^"]+)"', r"vqd='([^']+)'"]:
        m = re.search(pat, r.text)
        if m:
            return m.group(1)
    return None


def ddg_images(query: str, max_pages: int = 2) -> list[dict]:
    vqd = ddg_vqd(query)
    if not vqd:
        return []
    results = []
    next_url = None
    for _ in range(max_pages):
        if next_url:
            url = "https://duckduckgo.com/" + next_url.lstrip("/")
            params = None
        else:
            url = "https://duckduckgo.com/i.js"
            params = {"l": "us-en", "o": "json", "q": query, "vqd": vqd, "f": ",,,", "p": "1"}
        rr = session.get(url, params=params, headers={**HEADERS, "Referer": "https://duckduckgo.com/"}, timeout=30)
        if rr.status_code != 200:
            break
        data = rr.json()
        results.extend(data.get("results") or [])
        next_url = data.get("next")
        if not next_url:
            break
        time.sleep(0.5)
    return results


def clean_name(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s[:80] or "dribbble-logo"


def ext_for(content_type: str | None, url: str) -> str:
    ct = (content_type or "").split(";")[0].strip().lower()
    if ct == "image/jpeg":
        return ".jpg"
    if ct == "image/png":
        return ".png"
    if ct == "image/webp":
        return ".webp"
    if ct == "image/gif":
        return ".gif"
    suffix = Path(urlparse(url).path).suffix.lower()
    return suffix if suffix in [".jpg", ".jpeg", ".png", ".webp", ".gif"] else ".jpg"


raw = []
for q in QUERIES:
    for item in ddg_images(q, max_pages=2):
        src = item.get("url") or ""
        img = item.get("image") or item.get("thumbnail") or ""
        if "dribbble.com/shots" not in src or "cdn.dribbble.com" not in img:
            continue
        raw.append({
            "query": q,
            "title": item.get("title") or "",
            "source_url": src,
            "image_url": img,
            "thumbnail_url": item.get("thumbnail") or "",
            "height": item.get("height"),
            "width": item.get("width"),
        })

seen = set()
refs = []
for item in raw:
    key = item["image_url"].split("?")[0]
    if key in seen:
        continue
    seen.add(key)
    refs.append(item)
refs = refs[:40]

downloaded = []
for i, item in enumerate(refs, start=1):
    try:
        r = session.get(item["image_url"], headers={**HEADERS, "Referer": "https://dribbble.com/"}, timeout=45)
        if r.status_code != 200 or not r.content:
            continue
        ext = ext_for(r.headers.get("content-type"), item["image_url"])
        path = IMG_DIR / f"{i:02d}-{clean_name(item['title'])}{ext}"
        path.write_bytes(r.content)
        downloaded.append({**item, "local_file": str(path), "bytes": len(r.content), "content_type": r.headers.get("content-type")})
        time.sleep(0.15)
    except Exception as exc:
        print("download failed", item.get("image_url"), exc)

try:
    from PIL import Image, ImageDraw

    thumbs = []
    for item in downloaded:
        try:
            p = Path(item["local_file"])
            im = Image.open(p).convert("RGB")
            im.thumbnail((260, 195), Image.LANCZOS)
            canvas = Image.new("RGB", (280, 245), "white")
            canvas.paste(im, ((280 - im.width) // 2, 10 + (195 - im.height) // 2))
            ImageDraw.Draw(canvas).text((10, 215), p.stem[:34], fill=(20, 20, 20))
            thumbs.append(canvas)
        except Exception:
            pass
    if thumbs:
        cols = 4
        rows = (len(thumbs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 280, rows * 245), (245, 245, 245))
        for idx, im in enumerate(thumbs):
            sheet.paste(im, ((idx % cols) * 280, (idx // cols) * 245))
        sheet.save(OUT / "contact-sheet.jpg", quality=92)
except Exception as exc:
    print("contact sheet failed:", exc)

(OUT / "metadata.json").write_text(json.dumps(downloaded, indent=2), encoding="utf-8")

lines = [
    "# Dribbble top logo design references",
    "",
    "Scraped via DuckDuckGo image results constrained to `dribbble.com/shots` and downloaded from `cdn.dribbble.com` for reference/moodboard use.",
    "",
    "> Copyright remains with original Dribbble creators. Use these as visual references only; do not copy, redistribute, or submit them as original work.",
    "",
    f"Total downloaded: {len(downloaded)}",
    "",
]
for idx, item in enumerate(downloaded, start=1):
    rel = Path(item["local_file"]).relative_to(OUT)
    lines += [
        f"## {idx}. {item['title']}",
        "",
        f"![{item['title']}]({rel.as_posix()})",
        "",
        f"- Source: {item['source_url']}",
        f"- CDN image: {item['image_url']}",
        f"- Local file: `{rel.as_posix()}`",
        "",
    ]
(OUT / "README.md").write_text("\n".join(lines), encoding="utf-8")

html = [
    '<!doctype html><meta charset="utf-8"><title>Dribbble logo refs</title>',
    '<style>body{font-family:Inter,Arial,sans-serif;background:#f7f7f7;margin:32px}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:20px}.card{background:white;border-radius:14px;padding:14px;box-shadow:0 2px 12px #0001}img{width:100%;height:200px;object-fit:contain;border-radius:10px;background:#fafafa}.title{font-weight:700;margin:10px 0 6px}.src{font-size:12px;word-break:break-all;color:#555}</style>',
    '<h1>Dribbble top logo references</h1><p>Reference-only moodboard. Copyright remains with original creators.</p><div class="grid">',
]
for item in downloaded:
    rel = Path(item["local_file"]).relative_to(OUT).as_posix()
    html.append(f'<div class="card"><img src="{rel}"><div class="title">{item["title"]}</div><div class="src"><a href="{item["source_url"]}">Dribbble source</a></div></div>')
html.append("</div>")
(OUT / "index.html").write_text("\n".join(html), encoding="utf-8")

print(json.dumps({"out_dir": str(OUT), "downloaded": len(downloaded)}, indent=2))
