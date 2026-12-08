# Your Houseplant's One-Line Review of You

Entry for the Make.fun bounty **"Your Houseplant's One-Line Review of You"**
(slug: `u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277`).

## The entry

> Two stars. You water me like a fire alarm — panic, flood, drought — and call my brown leaf 'character.'

103 characters, one line, UTF-8. The plant reviews its caretaker in its own
voice: a two-star rating, a vivid watering complaint (panic, flood, drought),
and a punchline about the owner rebranding neglect as "character".

## How to run

```bash
python3 main.py            # writes entry.txt to /output
OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` is deterministic and dependency-free: it writes the fixed entry
text to `<OUTPUT_DIR>/entry.txt` (default `/output`).

## Files

- `main.py` — entrypoint, writes the entry text
- `LICENSE` — MIT
- `README.md` — this file
- `STRATEGY.md` — how the entry answers the judge's criteria
- `.makefun/owner.json` — wallet claim file
