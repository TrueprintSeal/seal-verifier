#!/usr/bin/env python3
"""TRUEPRINT seal verifier – recompute a "Screenshot me" fingerprint yourself.

A TRUEPRINT seal is a SHA-256 fingerprint of what a post said and when we sealed it:

    sha256( lower(trim(link)) | lower(handle) | trim(text) | sealed_unix [| screenshot_sha256] )

If you get the same fingerprint, the seal is exactly what was published at that second –
nobody (including us) changed the text or the time afterwards.

Usage
    python3 verify.py <fingerprint>                  fetch the seal data from trueprint.xyz and check it
    python3 verify.py seal.json                      check a saved seal data file
    python3 verify.py seal.json screenshot.png       also check the screenshot file against the seal

No extra packages needed. Python 3.8 or newer.
License: MIT.
"""
import hashlib
import json
import re
import sys
import urllib.request

DATA_URL = "https://trueprint.xyz/seal/data/{}.json"


def fingerprint(link, handle, text, sealed_unix, screenshot_sha256=None):
    base = f"{link.strip().lower()}|{handle.lower()}|{text.strip()}|{int(sealed_unix)}"
    if screenshot_sha256:
        base += f"|{screenshot_sha256}"
    return hashlib.sha256(base.encode("utf-8")).hexdigest()


def load(arg):
    if re.fullmatch(r"[0-9a-fA-F]{64}", arg):
        req = urllib.request.Request(DATA_URL.format(arg.lower()), headers={"User-Agent": "trueprint-seal-verifier/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    with open(arg, encoding="utf-8") as f:
        return json.load(f)


def check(data, screenshot_path=None):
    expected = data["fingerprint"].lower()
    got = fingerprint(data["link"], data["handle"], data["text"], data["sealed_unix"], data.get("screenshot_sha256"))
    print(f"Post:        {data['link']}")
    print(f"Account:     @{data['handle']}")
    print(f"Sealed:      {data.get('sealed_utc', data['sealed_unix'])} UTC")
    print(f"Text:        {data['text'][:200]}{'…' if len(data['text']) > 200 else ''}")
    print(f"Published:   {expected}")
    print(f"Recomputed:  {got}")
    ok = got == expected
    print("RESULT:      MATCH ✓ – text and time are unchanged" if ok else "RESULT:      NO MATCH ✗ – the data does not fit this fingerprint")
    if screenshot_path:
        with open(screenshot_path, "rb") as f:
            img = hashlib.sha256(f.read()).hexdigest()
        if not data.get("screenshot_sha256"):
            print("Screenshot:  this seal was made without a screenshot")
        elif img == data["screenshot_sha256"]:
            print("Screenshot:  MATCH ✓ – this is the sealed screenshot")
        else:
            print("Screenshot:  NO MATCH ✗ – this file is not the sealed screenshot")
            ok = False
    return ok


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    try:
        d = load(sys.argv[1])
    except Exception as e:
        print(f"Could not load the seal: {e}")
        sys.exit(2)
    if "error" in d:
        print(d["error"])
        sys.exit(2)
    sys.exit(0 if check(d, sys.argv[2] if len(sys.argv) > 2 else None) else 1)
