#!/usr/bin/env python3
"""Write the entry text deterministically (same output every run)."""
import os

ENTRY = """I didn't add 400 lines of config to print 'hello world' — I added them so when it breaks in prod, it fails with enterprise-grade observability, retries, and a feature flag to turn itself off."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY.rstrip("\n") + "\n")

if __name__ == "__main__":
    main()
