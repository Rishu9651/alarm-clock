# Alarm Clock CLI

A simple Python command-line alarm clock. Set alarms, persist them to a JSON file, and get alerted when time matches.

**Built for:** 30-minute engineering exercise — CLI only, no web UI, no database.

## Quick Start

```powershell
cd alarm-clock
py alarm.py add 07:30 -l "Wake up"
py alarm.py list
py alarm.py due
py alarm.py run
```

> **Windows note:** If `python` opens Microsoft Store, use `py` or `.\alarm.bat` instead.

Press `Ctrl+C` to stop watch mode.

## Commands

| Command | Description |
|---------|-------------|
| `add HH:MM [-l LABEL]` | Create a new alarm |
| `list` | Show all alarms |
| `due` | Show alarms due at the current time |
| `delete ID` | Remove alarm by id |
| `run` | Start watch mode — rings at scheduled time |

## Example

```
$ py alarm.py add 14:30 -l "Coffee"
Added: [a1b2c3d4] 14:30 "Coffee" [on]

$ py alarm.py list
[a1b2c3d4] 14:30 "Coffee" [on]

$ py alarm.py due
No alarms due at 10:15.

$ py alarm.py run
Running... Press Ctrl+C to stop.
  [a1b2c3d4] 14:30 "Coffee" [on]

*** ALARM! 14:30 — Coffee ***
```

## Project Structure

```
alarm-clock/
├── alarm.py              # CLI entry point (argparse + run loop)
├── alarm_manager.py      # Business logic (add, delete, due_now)
├── storage.py            # Read/write alarms.json
├── models.py             # Alarm data model
├── alarms.json           # Persisted alarms
├── alarm.bat             # Windows launcher (uses py)
├── requirements.txt
├── README.md
└── tests/
    └── test_alarm_manager.py
```

## Design Decisions

| Decision | Why |
|----------|-----|
| **4-file split** | CLI, logic, storage, and model are separate — easy to test and change |
| **JSON file storage** | No setup needed; fine for a single-user CLI tool |
| **Watch mode (`run`)** | Polls every second; self-contained, works on Windows/Mac/Linux |
| **Time as `HH:MM` string** | Simple to save in JSON and compare in `due_now` |
| **Scoped MVP** | add / list / due / delete / run — complete flow over extra features |

## How It Works

```
User command  →  alarm.py  →  alarm_manager.py  →  storage.py  →  alarms.json
                                    ↓
                              due_now() checks if current time matches alarm
                                    ↓
                              ring() prints message + beeps
```

## Tests

```powershell
py -m pip install pytest
py -m pytest tests/ -v
```

Tests cover: add + save, delete, due-time matching, time parsing, and model serialization.

## Requirements

- Python 3.10+
- No runtime dependencies (stdlib only)

## License

MIT
