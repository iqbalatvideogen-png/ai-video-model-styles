#!/usr/bin/env python3
"""Preflight final video-model prompt files before submission.

For each prompt (.txt) file, checks that:
  - the chosen look's frozen style block (from templates/style-blocks.md) appears exactly once, verbatim
  - every character card in --cast that is named in the prompt's CHARACTERS section appears verbatim
    (and each listed --require role appears)
  - no shortcuts like "same character", "same style as above", "..." identity locks
  - no hex/RGB colour notation
  - no banned studio/franchise names (configurable)
  - timed beats exist and cover the duration given by --duration
  - an AVOID section exists and forbids on-screen text

Usage:
  python3 prompt_preflight.py PROMPT_OR_DIR [...] --look LOOK_ID [--cast cast.json]
                              [--require hero,dog] [--duration 10] [--blocks path/to/style-blocks.md]
  python3 prompt_preflight.py --list-looks
Exit code 1 if any prompt fails.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_BLOCKS = os.path.join(HERE, "..", "templates", "style-blocks.md")
BANNED = ["ghibli", "miyazaki", "totoro", "disney", "pixar", "minecraft", "mickey", "cuphead",
          "fleischer", "betty boop", "looney", "studio trigger", "dreamworks", "aardman", "laika"]
SHORTCUTS = [r"same character", r"same style as", r"as above", r"as before", r"the same (?:guy|man|woman|hero) as",
             r"identical to (?:the )?previous"]


def load_blocks(path):
    text = open(path, encoding="utf-8").read()
    blocks = {}
    for m in re.finditer(r"```style id=([\w-]+)\n(.*?)\n```", text, re.S):
        blocks[m.group(1)] = m.group(2).strip()
    return blocks


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def check_prompt(path, text, block, cast, require, duration):
    errs, warns = [], []
    nt = norm(text)
    n = nt.count(norm(block))
    if n != 1:
        errs.append(f"style block appears {n} times (must be exactly once, verbatim)")
    for role in require:
        card = cast.get(role)
        if card is None:
            errs.append(f"required role '{role}' has no card in --cast")
        elif nt.count(norm(card)) != 1:
            errs.append(f"character card for '{role}' missing or not verbatim/exactly once")
    for role, card in cast.items():
        if role not in require and norm(card) in nt:
            if nt.count(norm(card)) > 1:
                errs.append(f"character card for '{role}' repeated")
    low = text.lower()
    for pat in SHORTCUTS:
        if re.search(pat, low):
            errs.append(f"identity shortcut found: /{pat}/ ; repeat the full card instead")
    if re.search(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b|\brgb\s*\(|\bpantone\b", text):
        errs.append("technical colour notation found (hex/RGB/Pantone); use plain colour words")
    for b in BANNED:
        if re.search(r"\b" + re.escape(b) + r"\b", low):
            errs.append(f"banned studio/franchise name '{b}'; describe the visual qualities instead")
    beats = [(float(a), float(b)) for a, b in re.findall(r"\[(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)\s*s\]", text)]
    if not beats:
        errs.append("no timed beats like [0-3s]")
    else:
        beats.sort()
        if beats[0][0] > 0.01:
            errs.append(f"first beat starts at {beats[0][0]}s, not 0")
        for (a0, a1), (b0, b1) in zip(beats, beats[1:]):
            if abs(a1 - b0) > 0.01:
                warns.append(f"beat gap/overlap between {a1}s and {b0}s")
        if duration and abs(beats[-1][1] - duration) > 0.01:
            errs.append(f"beats end at {beats[-1][1]}s but the clip is {duration}s")
        for a0, a1 in beats:
            if a1 - a0 < 2.0:
                warns.append(f"beat [{a0}-{a1}s] is under 2 s; one action may not finish")
    if "AVOID" not in text:
        errs.append("no AVOID section")
    elif not re.search(r"no (?:on-screen )?text|no (?:visible )?(?:text|letters)", low):
        errs.append("AVOID section does not forbid on-screen text")
    words = len(text.split())
    if words > 420:
        warns.append(f"{words} words; long prompts often lose late instructions (aim 180-320)")
    return errs, warns


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--look")
    ap.add_argument("--cast", help="JSON {role: full character card text}")
    ap.add_argument("--require", default="", help="comma-separated roles that must appear in every prompt")
    ap.add_argument("--duration", type=float, default=0)
    ap.add_argument("--blocks", default=DEFAULT_BLOCKS)
    ap.add_argument("--list-looks", action="store_true")
    a = ap.parse_args()
    blocks = load_blocks(a.blocks)
    if a.list_looks:
        for k in blocks:
            print(k)
        return
    if not a.paths or not a.look:
        ap.error("give prompt files/dirs and --look (or --list-looks)")
    if a.look not in blocks:
        sys.exit(f"unknown look '{a.look}'. Known: {', '.join(blocks)}")
    cast = json.load(open(a.cast)) if a.cast else {}
    require = [r for r in a.require.split(",") if r]
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            files += [os.path.join(p, f) for f in sorted(os.listdir(p)) if f.endswith(".txt")]
        else:
            files.append(p)
    bad = 0
    for f in files:
        errs, warns = check_prompt(f, open(f, encoding="utf-8").read(), blocks[a.look], cast, require, a.duration)
        print(f"== {f}: {'PASS' if not errs else 'FAIL'}")
        for e in errs:
            print("  ERROR", e)
        for w in warns:
            print("  WARN ", w)
        bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
