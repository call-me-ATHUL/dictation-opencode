# dictate-opencode

Open a new terminal anywhere on this machine, run one command, speak —
your words land in OpenCode's input prompt, ready to edit and send.

```
dictate-opencode
```

Flow: app records via **Superwhisper** → press `Enter` to stop →
transcript shown → `Enter` launches `opencode --prompt "<text>"` in the
current directory (prefilled, not sent). `e` edits in `$EDITOR`,
`r` re-dictates, `q` quits.

Installed as `~/.local/bin/dictate-opencode` → symlink to
`~/Projects/dictation-opencode/dictate-opencode` (Python 3 stdlib only).

## Modes

| Command | What happens |
|---|---|
| `dictate-opencode` | Dictate once → prefill interactive OpenCode prompt |
| `dictate-opencode --run` | Dictate once → `opencode run "<text>"` (one-shot, auto-sends) |
| `dictate-opencode --watch` | Detection mode: every new Superwhisper dictation is forwarded automatically. With `--run` it loops; prefill mode launches the TUI on the first one then exits |
| `dictate-opencode --watch --run` | Continuous: dictate anywhere, each one runs in OpenCode |
| `dictate-opencode --type` | Type/paste the prompt (no mic) |
| `dictate-opencode --text "…"` | Use given text directly (scripts) |

Useful flags: `--dir DIR`, `-c/--continue`, `-s/--session ID`,
`-m/--model …` and `--agent …` (`--run` only), `--auto`, `--fork` (`--run`),
`--device NAME` (Superwhisper mic), `--no-edit`, `--dry-run`
(print the exact `opencode` command instead of launching it).

## Notes

- Dictation text is fetched from `superwhisper history list` (newest entry
  after recording stops) — no clipboard mangling, no new STT model.
- OpenCode is launched via `~/.local/bin/opencode` so its XDG/TMPDIR
  wrapper applies.
- Requires Superwhisper running/warm (`superwhisper status` shows
  `ready`/phase). If a dictation never appears, the app times out after
  30s (`--timeout`) and suggests `--type`.

## Test

```sh
python3 -m unittest discover -s tests -v
dictate-opencode --dry-run --text "hello opencode"
dictate-opencode --dry-run --run --text "hello opencode"
```
