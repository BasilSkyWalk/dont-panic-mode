# Contributing words

The whole word list lives in [`words.json`](words.json) — one flat JSON array. To add a word:

1. Add it to `words.json` (roughly grouped by book moment: towels → Deep Thought → Vogons → Marvin → the rest).
2. Run `python3 scripts/validate_words.py` — CI runs the same check on your PR.
3. Open a PR with a one-line description. Bonus points if the description doesn't panic.

## What makes a good spinner word

- **Present-continuous vibe.** It shows while Claude is working, so it should read like something in progress: *Consulting the Guide*, *Enduring Vogon poetry*. Short exclamations work too if they're funny in context (*Don't panic*, *Oh no not again*).
- **A riff, not a quote.** Keep entries as short original phrases referencing the books — don't paste sentences from the text.
- **Short** — 32 characters max, it's a spinner not a subtitle.
- **No trailing dots** — the spinner animates its own `…`.
- **Starts with a capital letter**, matching the built-in verbs.
- **Funny to a fan, harmless to everyone**: no profanity, no politics, no religion, nothing that reads as an insult to the user.

Duplicates (case-insensitive) are rejected by the validator.

## Beyond words

Bug fixes and improvements to the scripts/commands are welcome too. Run the tests first:

```
python3 -m unittest discover -s tests -v
```
