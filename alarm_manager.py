"""Create, delete, and check alarms."""

from datetime import datetime

from models import Alarm
from storage import ALARMS_FILE, load_alarms, save_alarms


class AlarmManager:
    def __init__(self, storage_path=None):
        self.path = storage_path or ALARMS_FILE
        self.alarms = load_alarms(self.path)

    def save(self):
        save_alarms(self.alarms, self.path)

    def add(self, time_str, label=""):
        alarm = Alarm(time=time_str, label=label)
        self.alarms.append(alarm)
        self.save()
        return alarm

    def delete(self, alarm_id):
        before = len(self.alarms)
        self.alarms = [a for a in self.alarms if a.id != alarm_id]
        if len(self.alarms) < before:
            self.save()
            return True
        return False

    def due_now(self, now=None):
        """Return alarms that should ring right now."""
        now = now or datetime.now()
        current = (now.hour, now.minute)
        due = []
        for alarm in self.alarms:
            if not alarm.enabled:
                continue
            try:
                h, m = map(int, self.parse_time(alarm.time).split(":"))
            except ValueError:
                continue
            if (h, m) == current:
                due.append(alarm)
        return due

    @staticmethod
    def parse_time(value):
        """Check time is valid HH:MM."""
        parts = value.strip().split(":")
        if len(parts) != 2:
            raise ValueError(f"Use HH:MM format, got: {value}")
        hour, minute = int(parts[0]), int(parts[1])
        if hour < 0 or hour > 23 or minute < 0 or minute > 59:
            raise ValueError(f"Invalid time: {value}")
        return f"{hour:02d}:{minute:02d}"
