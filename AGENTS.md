# dictate-opencode — local map

Terminal dictation app: Superwhisper (STT, already installed) → text →
OpenCode CLI input prompt (`opencode --prompt`, or `opencode run --run`).

- `dictate-opencode` — the whole app (single python3 stdlib script, executable)
- `tests/test_dictate_opencode.py` — argv building + Superwhisper history parsing
- `README.md` — usage/modes

Installed: `~/.local/bin/dictate-opencode` symlinks to the script above.
Superwhisper contract used: `superwhisper start|stop|cancel`,
`superwhisper history list --limit N` → JSON `items[].timestamp`,
`items[].metadata.result|llmResult|rawResult`.
Verify without a mic: `dictate-opencode --dry-run --text "hi"`.
Full suite: `python3 -m unittest discover -s tests -v` from this dir.
