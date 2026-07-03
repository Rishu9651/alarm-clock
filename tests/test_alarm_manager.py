"""Tests for alarm manager."""

import json
from datetime import datetime

import pytest

from alarm_manager import AlarmManager
from models import Alarm


@pytest.fixture
def manager(tmp_path):
    path = tmp_path / "alarms.json"
    return AlarmManager(storage_path=path)


def test_add_and_save(manager, tmp_path):
    alarm = manager.add("07:30", label="Wake up")
    assert alarm.label == "Wake up"
    data = json.loads((tmp_path / "alarms.json").read_text())
    assert data[0]["time"] == "07:30"


def test_delete(manager):
    alarm = manager.add("08:00")
    assert manager.delete(alarm.id) is True
    assert manager.alarms == []


def test_due_now(manager):
    manager.add("14:30", label="Meeting")
    now = datetime(2026, 7, 3, 14, 30)
    due = manager.due_now(now)
    assert len(due) == 1
    assert due[0].label == "Meeting"


def test_due_now_skips_disabled(manager):
    alarm = manager.add("09:00")
    manager.alarms[0].enabled = False
    now = datetime(2026, 7, 3, 9, 0)
    assert manager.due_now(now) == []


def test_parse_time():
    assert AlarmManager.parse_time("7:5") == "07:05"
    with pytest.raises(ValueError):
        AlarmManager.parse_time("25:00")


def test_alarm_roundtrip():
    alarm = Alarm(time="06:45", label="Gym")
    restored = Alarm.from_dict(alarm.to_dict())
    assert restored.time == alarm.time
    assert restored.label == alarm.label
