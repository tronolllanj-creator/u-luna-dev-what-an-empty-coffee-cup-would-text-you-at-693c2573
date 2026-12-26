#!/usr/bin/env python3
# make.fun u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573
# writes one line to OUTPUT_DIR/entry.txt
import os
# verbatim text from prompt
TEXT = "Hey, it's 3 PM. I've been empty since noon. I used to be a nice mug. Now I'm just a hollow threat. Please pour coffee or I start stealing office chairs."

# default output dir, override via env
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# build content = TEXT + single newline
content = ''.join((TEXT, chr(10)))

# validate: 1..160 chars and non-empty line
if not (1 <= len(content) <= 160 and content.strip()):
    raise ValueError(f"bad content length or empty: {len(content)}")

# primary output path
os.makedirs(OUTPUT_DIR, exist_ok=True)
primary = os.path.join(OUTPUT_DIR, "entry.txt")
with open(primary, "w", encoding="utf-8") as f:
    f.write(content)

# best-effort mirror to /output/entry.txt when OUTPUT_DIR is not /output
if os.path.normpath(OUTPUT_DIR) != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(content)
    except Exception:
        pass

# report
print(primary)
print(len(content))