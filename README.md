# dont-panic-mode 🚀

Hitchhiker's Guide to the Galaxy spinner words for [Claude Code](https://claude.com/claude-code).

Claude Code shows little animated verbs while it works — *Cascading…*, *Metamorphing…*, *Pondering…*. This plugin replaces them with words a hoopy frood would actually use:

```
✳ Don't panic…                 ✳ Consulting the Guide…
✳ Counting to 42…              ✳ Enduring Vogon poetry…
✳ Grabbing the towel…          ✳ Brain the size of a planet…
```

50 curated phrases spanning towels, Deep Thought, Vogon bureaucracy, Marvin's mood, and the occasional bowl of petunias.

## Install

```
/plugin marketplace add BasilSkyWalk/dont-panic-mode
/plugin install dont-panic@dont-panic-mode
```

Then turn it on:

```
/dont-panic:on          # only Guide words (full experience)
/dont-panic:on append   # mix Guide words in with the defaults
```

Start a new Claude Code session and enjoy. To go back:

```
/dont-panic:off
```

**Tip:** third-party marketplaces don't auto-update by default. To get new words as they land, run `/plugin` → **Marketplaces** → `dont-panic-mode` → **Enable auto-update**.

## How it works

Claude Code reads spinner words from a `spinnerVerbs` entry in your settings file — `~/.claude/settings.json`, or `$CLAUDE_CONFIG_DIR/settings.json` if you use a custom config dir:

```json
{
  "spinnerVerbs": {
    "mode": "replace",
    "verbs": ["Don't panic", "Consulting the Guide", "Counting to 42"]
  }
}
```

Plugins can't ship this setting directly, so `/dont-panic:on` runs a small script that merges it into your `settings.json` — a backup is written to `settings.json.bak` first, and no other setting is touched. `/dont-panic:off` removes it again.

**Don't want the plugin?** Copy the snippet above into `~/.claude/settings.json` and paste in the words from [`words.json`](words.json).

## Caveats

- `spinnerVerbs` is an **undocumented** Claude Code setting (verified working as of v2.1.x). A future version could change or remove it — if the spinner goes back to the defaults, check this repo for updates.
- The setting lives in *your* settings file, so it survives uninstalling the plugin. Run `/dont-panic:off` before uninstalling if you want the defaults back.

## Contributing words

Froody words are always welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Short version: add your word to [`words.json`](words.json), run `python3 scripts/validate_words.py`, open a PR.

## License

[MIT](LICENSE). Not affiliated with the Douglas Adams estate — the word list is made of short original phrases riffing on the books, not excerpts from them.
