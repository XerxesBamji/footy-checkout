# Footy Checkout: notes for Claude Code

- Static site. All game code is in `public/index.html`, with no framework, bundler or build step. Keep it that way unless asked.
- Netlify serves `public/` (see `netlify.toml`).
- Test with a local server at phone width (390px). Opening the file directly fails, because it fetches `data/*.json`.
- `public/data/*.json` is generated. Change `tools/build.py` or `tools/extra.py`, not the JSON.
- Saved games live in localStorage under `footy-checkout-1`. Keep old saves loading when the shape changes.
- `window.claude?.hot` calls only matter in the Claude artifact copy and are harmless elsewhere.

Product decisions:
- Every new game or leg deals a random question. There is no category picker, on purpose.
- The score panel shows how many checkouts are possible, and how many land on exactly zero.
- Always dark, with frosted-glass panels over a fixed dartboard.
- Finish is 0 to -10 by default, with exactly 0 as an option.
