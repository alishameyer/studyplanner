"""US10: Nur Warnungen und Restminuten, keine Ausgabe eines Zeitplans."""

import unittest
from contextlib import redirect_stdout
from copy import deepcopy
from datetime import date
from io import StringIO
from unittest.mock import patch

from app.controller import run
from logic.availability import set_availability
from logic.capacity import calculate_shortfalls
from logic.tasks import add_subject, create_task, complete_task
from persistence.storage import empty_data
from user_interface.cli import MENU
from user_interface.display import show_shortfalls

TODAY = date(2030, 1, 7)


class CapacityTests(unittest.TestCase):
    def setUp(self):
        self.data = empty_data()
        add_subject(self.data, "Python")

    def add(self, title, deadline="2030-01-09", minutes=60, priority=2):
        return create_task(
            self.data, title, "Python", deadline, minutes, priority
        )

    def test_shared_capacity_not_double_counted(self):
        low = self.add("Niedrig", priority=1)
        self.add("Hoch", priority=3)
        set_availability(self.data, "2030-01-07", 90)
        result = calculate_shortfalls(self.data, TODAY)
        self.assertEqual(result, [{
            "task_id": low, "missing_minutes": 30, "overdue": False,
        }])

    def test_earlier_deadline_precedes_priority(self):
        later = self.add("Später", "2030-01-10", priority=3)
        self.add("Früher", "2030-01-08", priority=1)
        set_availability(self.data, "2030-01-07", 60)
        self.assertEqual(
            calculate_shortfalls(self.data, TODAY)[0]["task_id"], later
        )

    def test_same_day_deadline_and_overdue(self):
        self.add("Heute", "2030-01-07")
        old = self.add("Alt", "2030-01-06", minutes=20)
        set_availability(self.data, "2030-01-06", 500)
        set_availability(self.data, "2030-01-07", 60)
        self.assertEqual(calculate_shortfalls(self.data, TODAY), [{
            "task_id": old, "missing_minutes": 20, "overdue": True,
        }])

    def test_repeated_check_preserves_data(self):
        self.add("Üben")
        set_availability(self.data, "2030-01-07", 30)
        before = deepcopy(self.data)
        first = calculate_shortfalls(self.data, TODAY)
        self.assertEqual(first, calculate_shortfalls(self.data, TODAY))
        self.assertEqual(self.data, before)
        self.assertIsInstance(first, list)
        self.assertEqual(set(first[0]), {
            "task_id", "missing_minutes", "overdue",
        })

    def test_completed_and_fully_covered_tasks_have_no_warning(self):
        task_id = self.add("Erledigt")
        complete_task(self.data, task_id)
        self.add("Genug Zeit")
        set_availability(self.data, "2030-01-07", 60)
        self.assertEqual(calculate_shortfalls(self.data, TODAY), [])

    def test_warning_shows_title_deadline_missing_and_overdue(self):
        self.add("Überfällige Übung", "2030-01-06", minutes=30)
        output = StringIO()
        with redirect_stdout(output):
            show_shortfalls(self.data, calculate_shortfalls(self.data, TODAY))
        text = output.getvalue()
        for expected in ("Überfällige Übung", "06.01.2030", "30 Min.",
                         "ÜBERFÄLLIG"):
            self.assertIn(expected, text)

    def test_empty_data_has_no_warning(self):
        self.assertEqual(calculate_shortfalls(self.data, TODAY), [])

    def test_only_agreed_menu_options_remain(self):
        self.assertNotIn("Lernplan", MENU)
        self.assertNotIn("umbenennen", MENU)
        self.assertNotIn("löschen", MENU)
        with patch("builtins.input", side_effect=["11", "12", "13", "0"]):
            with redirect_stdout(StringIO()) as output:
                self.assertEqual(run("__missing_parent__/data.json"), 0)
        self.assertEqual(output.getvalue().count("Ungültige Menüauswahl"), 3)
