# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Shanumameyra/session-expired-one-liner/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Shanumameyra/session-expired-one-liner/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the make.fun bounty
[Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e):
a program that writes one line of at most 199 characters — the
"your session has expired, please log in again" notice, rewritten as
funny and as painful as possible — to `/output/entry.txt`.

## The line (114 characters)

> Your session has expired. Please log in again, retype the masterpiece you just finished, and pretend we never met.

## Why this line

- **Comic timing first:** the joke lands on its final words. The setup
  ("retype the masterpiece you just finished") is painful but ordinary;
  the punchline — *pretend we never met* — reframes the whole notice as
  a breakup, with the website doing the dumping.
- **Original take:** not a stock "your work is gone" gag. The session
  doesn't just expire; it gaslights you, acting like a stranger after
  watching you work.
- **Economy:** every word earns its place. No restating the notice, no
  explaining the joke, no padding.
- **Sting:** anyone who has just lost unsaved work to a login screen
  feels the wince in "retype the masterpiece you just finished".

## Files

- `main.py` — Python 3, standard library only. Copies `line.txt` to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Deterministic:
  no network, no randomness, identical bytes on every run. Mirrors the
  gate (1–199 characters, not only white space, one line) with asserts.
- `line.txt` — the entry itself: 114 characters, one line, no trailing
  newline.
- `LICENSE` — MIT.
- `REPORT.md` — build notes and local check results.

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
wc -m out/entry.txt   # 114 characters, under the 199 cap
```

## License

MIT — see `LICENSE`.
