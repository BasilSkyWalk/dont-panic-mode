#!/usr/bin/env python3
"""Toggle Hitchhiker's Guide spinner verbs in Claude Code's user settings.

Usage:
    dont_panic.py on            # replace default spinner words with Guide ones
    dont_panic.py on append     # mix Guide words in with the defaults
    dont_panic.py off           # remove the customization, restore defaults

Writes settings.json in the Claude config dir — $CLAUDE_CONFIG_DIR if set (e.g.
when using profile aliases), otherwise ~/.claude (override with --settings for
testing).
A backup is saved next to the file as settings.json.bak before every write.
"""

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
WORDS_FILE = PLUGIN_ROOT / "words.json"
CONFIG_DIR = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
DEFAULT_SETTINGS = CONFIG_DIR / "settings.json"


def load_settings(path: Path) -> dict:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        return {}
    settings = json.loads(text)
    if not isinstance(settings, dict):
        raise ValueError(f"{path} does not contain a JSON object")
    return settings


def save_settings(path: Path, settings: dict) -> None:
    if path.exists():
        shutil.copy2(path, path.with_name(path.name + ".bak"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(settings, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["on", "off"])
    parser.add_argument(
        "mode",
        nargs="?",
        default="replace",
        choices=["replace", "append"],
        help="'replace' (default) shows only Guide words; 'append' mixes them with the defaults",
    )
    parser.add_argument("--settings", type=Path, default=DEFAULT_SETTINGS)
    args = parser.parse_args(argv)

    try:
        settings = load_settings(args.settings)
    except (json.JSONDecodeError, ValueError) as err:
        print(
            f"Error: {args.settings} is not valid JSON ({err}). "
            "Fix the file and run this again — nothing was changed.",
            file=sys.stderr,
        )
        return 1

    if args.action == "on":
        words = json.loads(WORDS_FILE.read_text(encoding="utf-8"))
        settings["spinnerVerbs"] = {"mode": args.mode, "verbs": words}
        save_settings(args.settings, settings)
        how = (
            "mixed in with the defaults"
            if args.mode == "append"
            else "replacing the defaults"
        )
        print(f"Don't panic! {len(words)} Guide spinner words are now active, {how}.")
        print("Start a new Claude Code session to see them. Grabbing the towel…")
    else:
        if "spinnerVerbs" in settings:
            del settings["spinnerVerbs"]
            save_settings(args.settings, settings)
            print(
                "Don't-panic mode off — default spinner words restored. "
                "So long, and thanks for all the fish."
            )
        else:
            print("Don't-panic mode was not on (no spinnerVerbs in settings). Nothing to do.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
