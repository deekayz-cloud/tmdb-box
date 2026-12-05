"""Combines the color manifests into one tmdb_box.json for the Mi Box launcher.

Fields: title, location, url_img (same shape as the Overflight files of the original repo).
"""
import hashlib
import json
import os
import random

OUTPUT_ROOT = os.getenv("OUTPUT_ROOT", "docs")

seen, combined = set(), []
for name in ("tmdb_movies_color.json", "tmdb_tv_color.json"):
    path = os.path.join(OUTPUT_ROOT, name)
    if not os.path.isfile(path):
        continue
    with open(path, encoding="utf-8") as f:
        for item in json.load(f):
            url = item.pop("url_1080p", None)
            if url and url not in seen:
                seen.add(url)
                # ?v=<hash of the picture>: the box fetches a re-rendered picture again under a new name
                local = os.path.join(OUTPUT_ROOT, url.split(".github.io/", 1)[-1].split("/", 1)[-1])
                if os.path.isfile(local):
                    with open(local, "rb") as img:
                        url += "?v=" + hashlib.sha1(img.read()).hexdigest()[:10]
                item["url_img"] = url
                combined.append(item)
random.shuffle(combined)
with open(os.path.join(OUTPUT_ROOT, "tmdb_box.json"), "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)
print(f"tmdb_box.json: {len(combined)} items")
