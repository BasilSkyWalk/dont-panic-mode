---
description: Turn off Hitchhiker's Guide spinner words, restore Claude Code defaults
allowed-tools: Bash(python3:*)
---

Turn off don't-panic mode by running this exact command with the Bash tool:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/dont_panic.py" off
```

The script removes the `spinnerVerbs` entry from the active Claude settings file — `$CLAUDE_CONFIG_DIR/settings.json` when a custom config dir is in use, `~/.claude/settings.json` otherwise — backing the file up to `settings.json.bak` first, leaving every other setting untouched, and restoring the default spinner words.

After it succeeds, relay the script's output to the user and remind them it takes effect in their next Claude Code session. If the script fails, show its error message — do not edit settings.json by hand.
