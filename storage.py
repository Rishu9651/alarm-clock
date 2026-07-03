"""Save and load alarms from alarms.json."""

import json
from pathlib import Path

from models import Alarm

ALARMS_FILE = Path(__file__).parent / "alarms.json"


def load_alarms(path=ALARMS_FILE):
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return []
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return []
    return [Alarm.from_dict(item) for item in data]


def save_alarms(alarms, path=ALARMS_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump([a.to_dict() for a in alarms], f, indent=2)
