# TRUEPRINT seal verifier

Check a TRUEPRINT **Screenshot me** seal yourself – no trust needed.

When a post on X is sealed (on [trueprint.xyz/seal](https://trueprint.xyz/seal) or by replying `@TruePrintSeal`),
we publish a SHA-256 fingerprint of what the post said and the exact second we sealed it.
If anyone changes even one letter or one second, the fingerprint is completely different.
This repository lets you recompute it.

## How the fingerprint is made

```
sha256( lower(trim(link)) + "|" + lower(handle) + "|" + trim(text) + "|" + sealed_unix  [+ "|" + screenshot_sha256] )
```

- `link` – the post link, e.g. `https://x.com/name/status/123…`
- `handle` – the account that wrote the post, without `@`
- `text` – the exact text of the post
- `sealed_unix` – the second we sealed it (Unix time)
- `screenshot_sha256` – only if a screenshot was sealed with it: the SHA-256 of the image file

All values for a seal are public: `https://trueprint.xyz/seal/data/<fingerprint>.json`

## Option 1: in your browser (no install)

Download `verify.html`, open it, paste a fingerprint and press **Load** → **Recompute**.
The calculation runs in your own browser.

## Option 2: Python

```
python3 verify.py <fingerprint>                 # fetch the seal data and check it
python3 verify.py seal.json                     # check a saved seal data file
python3 verify.py seal.json screenshot.png      # also check the screenshot file
```

No extra packages. Python 3.8 or newer.

Result `MATCH ✓` means: the text and the time are exactly what was sealed.

## What a seal proves – and what not

- ✅ What the post said, and that it existed at that time (or earlier).
- ✅ That we did not change it later.
- ❌ It does not say whether the post was right, honest or a good call. That is what the caller scoreboard on trueprint.xyz/seal measures over time.

Seals of posts are first reviewed by a human; the text becomes public after that review. The fingerprint is public from the first second.

---

TRUEPRINT – The School of Crypto · Proof, not hype. · [trueprint.xyz](https://trueprint.xyz) · [@TruePrintSeal](https://x.com/TruePrintSeal)

License: MIT
