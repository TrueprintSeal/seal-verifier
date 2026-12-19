# TRUEPRINT seal verifier

Recompute a TRUEPRINT **Screenshot me** seal yourself, on your own computer.

When a post on X is sealed (on [trueprint.xyz/seal](https://trueprint.xyz/seal) or by replying `@TruePrintSeal`),
we publish a SHA-256 fingerprint of what the post said and the second our system recorded it.
Change even one letter or one second in the input and the fingerprint is completely different.
This repository lets you recompute it.

## How the fingerprint is made

```
sha256( lower(trim(link)) + "|" + lower(handle) + "|" + trim(text) + "|" + sealed_unix  [+ "|" + screenshot_sha256] )
```

- `link` – the post link, e.g. `https://x.com/name/status/123…`
- `handle` – the account that wrote the post, without `@`
- `text` – the exact text of the post
- `sealed_unix` – the second our system recorded the seal (Unix time). This is our capture time, **not** an independent time proof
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

Result `MATCH ✓` means: the data you supplied produces exactly this fingerprint.
Result `NO MATCH ✗` means it does not. Both only concern the data you checked.

Offline self-test (no network): `python3 verify.py --selftest` recomputes the synthetic vectors in [`testvectors.json`](testvectors.json)
(MATCH vectors must match; changed text, time or screenshot must not). The browser page uses the same formula.

## What a fingerprint shows – and what not

- ✅ A matching SHA-256 fingerprint shows that the supplied canonical data (link, account, text, recorded time, optional screenshot hash) is identical to the data behind a previously published fingerprint.
- ✅ If you already hold a fingerprint from an independent source, a change to the data becomes visible.
- ❌ It does not independently prove when a post was published, who really wrote it, that the content is true, or that the record is complete.
- ❌ A hash does not prevent changes or deletion by itself; it makes a change to the checked data detectable against a reference you obtained earlier.
- ❌ The sealed time is the capture time recorded by our system. An independent proof of time is planned, not live.
- ❌ It does not say whether the post was right, honest or a good call. That is what the caller scoreboard on trueprint.xyz/seal measures over time.

Seals of posts are first reviewed by a human; the text becomes public after that review. The fingerprint is public from the first second.

---

TRUEPRINT – The School of Crypto · Proof, not hype. · [trueprint.xyz](https://trueprint.xyz) · [@TruePrintSeal](https://x.com/TruePrintSeal)

License: MIT
