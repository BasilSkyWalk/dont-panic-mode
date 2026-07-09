---
description: Turn on Hitchhiker's Guide spinner words (don't-panic mode)
argument-hint: "[append]"
allowed-tools: Bash(python3:*)
---

Turn on don't-panic mode by running this exact command with the Bash tool:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/dont_panic.py" on $ARGUMENTS
```

The script merges a `spinnerVerbs` entry into the active Claude settings file — `$CLAUDE_CONFIG_DIR/settings.json` when a custom config dir is in use, `~/.claude/settings.json` otherwise — backing it up to `settings.json.bak` first and leaving every other setting untouched. If the user passed `append`, the Guide words are mixed in with Claude Code's default spinner words; otherwise they replace them.

After it succeeds, relay the script's output to the user and remind them the new spinner words appear in their next Claude Code session. If the script fails, show its error message — do not edit settings.json by hand.
