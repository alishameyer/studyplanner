"""
Abnahme- und Grenzfalltests der Fachfunktionen und Dateiverarbeitung.
"""

import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from copy import deepcopy
from datetime import date, timedelta
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from logic.availability import (
    list_availability, set_availability,
)
from user_interface.cli import ask_int, choose_subject
from user_interface.display import (
    format_date, show_availability, show_shortfalls, show_tasks,
)
from app.controller import apply_change, main, run
from logic.capacity import calculate_shortfalls
from logic.progress import calculate_progress
from examples.sample_data import demo_data
from persistence.reader import empty_data, load_data
from persistence.writer import save_data
from logic.tasks import (
    add_subject, create_task, complete_task, find_task,
    select_tasks, edit_task,
)
from logic.validation import iso_day, validate_data

TODAY = date(2030, 1, 7)


class DomainTests(unittest.TestCase):
    def setUp(self):
        self.data = empty_data()
        add_subject(self.data, "Mathematik")
        add_subject(self.data, "Python")

    def add(self, title="Übung", days=2, minutes=120, priority=2):
        return create_task(
            self.data, title, "Python",
            (TODAY + timedelta(days=days)).isoformat(), minutes, priority,
        )

    def test_us01_subject_normal_and_invalid(self):
        self.assertEqual(add_subject(self.data, "  Statistik  "), "Statistik")
        for name in ("", "  ", "PYTHON", "Mathe\nTest"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                add_subject(self.data, name)

    def test_us02_task_fields_and_unique_ids(self):
        first, second = self.add(), self.add("Andere")
        self.assertEqual((first, second), (1, 2))
        self.assertFalse(find_task(self.data, first)["completed"])
        self.assertEqual(find_task(self.data, first)["estimated_minutes"], 120)

    def test_us02_invalid_input_changes_nothing(self):
        cases = [
            ("", "Python", "2030-01-09", 60, 2),
            ("X", "Fehlt", "2030-01-09", 60, 2),
            ("X", "Python", "2030-02-30", 60, 2),
            ("X", "Python", "2030-01-09", 0, 2),
            ("X", "Python", "2030-01-09", True, 2),
            ("X", "Python", "2030-01-09", 60, 4),
        ]
        for values in cases:
            before = deepcopy(self.data)
            with self.subTest(values=values), self.assertRaises(ValueError):
                create_task(self.data, *values)
            self.assertEqual(self.data, before)

    def test_us03_edit_preserves_id_status(self):
        task_id = self.add()
        complete_task(self.data, task_id)
        edit_task(
            self.data, task_id, "Neu", "Mathematik", "2030-01-10", 45, 3
        )
        task = find_task(self.data, task_id)
        self.assertEqual(task["id"], task_id)
        self.assertTrue(task["completed"])
        self.assertEqual(
            (task["title"], task["estimated_minutes"]), ("Neu", 45)
        )

    def test_us03_invalid_edit_is_atomic(self):
        task_id = self.add()
        before = deepcopy(self.data)
        with self.assertRaises(ValueError):
            edit_task(self.data, task_id, "Neu", "Python", "bad", 40, 1)
        self.assertEqual(self.data, before)
        with self.assertRaises(ValueError):
            complete_task(self.data, 999)

    def test_us04_sorted_separate_and_empty(self):
        first = self.add("Später", days=4)
        second = self.add("Früher", days=1)
        complete_task(self.data, first)
        output = StringIO()
        with redirect_stdout(output):
            show_tasks(self.data)
        text = output.getvalue()
        self.assertLess(text.index("Früher"), text.index("Erledigt:"))
        self.assertGreater(text.index("Später"), text.index("Erledigt:"))
        self.assertEqual([t["id"] for t in select_tasks(self.data)],
                         [second, first])
        with redirect_stdout(output):
            show_tasks(empty_data())
        self.assertIn("Keine Aufgaben", output.getvalue())

    def test_us05_complete_and_idempotent(self):
        task_id = self.add()
        complete_task(self.data, task_id)
        before = deepcopy(self.data)
        complete_task(self.data, task_id)
        self.assertEqual(self.data, before)
        self.assertEqual(calculate_shortfalls(self.data, TODAY), [])

    def test_us06_progress_two_of_five(self):
        for _ in range(5):
            self.add(minutes=30)
        complete_task(self.data, 1)
        complete_task(self.data, 3)
        self.assertEqual(calculate_progress(self.data), {
            "total": 5, "completed": 2, "open": 3,
            "percentage": 40,
        })
        self.assertEqual(calculate_progress(empty_data())["percentage"], 0)

    def test_us07_set_replace_and_invalid(self):
        day = TODAY.isoformat()
        set_availability(self.data, day, 60)
        set_availability(self.data, day, 90)
        self.assertEqual(self.data["availability"], [
            {"date": day, "available_minutes": 90}
        ])
        for minutes in (0, -1, 1.5, True):
            with self.subTest(minutes=minutes), self.assertRaises(ValueError):
                set_availability(self.data, day, minutes)
        set_availability(self.data, "2030-01-06", 60)
        self.assertEqual(len(self.data["availability"]), 2)

    def test_us08_sorted_sum_and_no_mutation(self):
        set_availability(self.data, "2030-01-09", 90)
        set_availability(self.data, "2030-01-07", 60)
        before = deepcopy(self.data)
        entries = list_availability(self.data)
        self.assertEqual(entries[0]["date"], "2030-01-07")
        output = StringIO()
        with redirect_stdout(output):
            show_availability(self.data)
            show_availability(empty_data())
        self.assertIn("Gesamt: 150 Min.", output.getvalue())
        self.assertIn("Noch keine Lernzeiten", output.getvalue())
        self.assertEqual(self.data, before)

    def test_us09_filter_by_subject(self):
        self.add()
        create_task(self.data, "Mathe", "Mathematik", "2030-01-10", 10, 1)
        self.assertEqual(len(select_tasks(self.data, "Python")), 1)
        add_subject(self.data, "Leer")
        self.assertEqual(select_tasks(self.data, "Leer"), [])
        with self.assertRaises(ValueError):
            select_tasks(self.data, "Unbekannt")

    def test_us10_120_minutes_only_90_before_deadline(self):
        task_id = self.add()
        for day, minutes in (("2030-01-07", 60), ("2030-01-08", 30),
                             ("2030-01-10", 90)):
            set_availability(self.data, day, minutes)
        result = calculate_shortfalls(self.data, TODAY)
        self.assertEqual(result, [{
            "task_id": task_id, "missing_minutes": 30, "overdue": False,
        }])

    def test_dates_and_numeric_console_edge_cases(self):
        self.assertEqual(format_date("2026-10-05"), "05.10.2026 (Montag)")
        for value in ("20300107", "2030-W02-1", "2030-02-30", 1):
            with self.subTest(value=value), self.assertRaises(ValueError):
                iso_day(value)
        for value in ("²", "abc", "1.5", ""):
            with patch("builtins.input", return_value=value):
                with self.assertRaises(ValueError):
                    ask_int("Zahl: ")
        with patch("builtins.input", return_value="0"):
            with redirect_stdout(StringIO()), self.assertRaises(ValueError):
                choose_subject(self.data)


class StorageAndIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "data.json"
        self.data = demo_data(TODAY)

    def test_us11_us12_roundtrip_unicode_status_and_ids(self):
        save_data(self.path, self.data)
        loaded = load_data(self.path)
        self.assertEqual(loaded, self.data)
        self.assertIn("üben", self.path.read_text(encoding="utf-8"))
        new_id = create_task(loaded, "Neu", "Mathematik", "2030-01-10", 30, 1)
        self.assertGreater(new_id, 3)

    def test_us12_missing_file_starts_empty(self):
        self.assertEqual(load_data(self.path), empty_data())
        self.assertFalse(self.path.exists())

    def test_us12_corrupt_files_remain_unchanged(self):
        for text in ("{", "[]", '{"schema_version":1,"schema_version":2}'):
            self.path.write_text(text)
            with self.subTest(text=text), self.assertRaises(ValueError):
                load_data(self.path)
            self.assertEqual(self.path.read_text(), text)

    def test_us12_invalid_schema_types_ids_and_references(self):
        changes = [
            lambda d: d.update(schema_version=True),
            lambda d: d.update(next_task_id=1),
            lambda d: d.update(tasks={}),
            lambda d: d["tasks"][0].update(completed="false"),
            lambda d: d["tasks"][0].update(priority=4),
            lambda d: d["tasks"][0].update(estimated_minutes=True),
            lambda d: d["tasks"][0].update(subject="Unbekannt"),
            lambda d: d["tasks"][0].update(deadline="2030-02-30"),
            lambda d: d["tasks"].append(deepcopy(d["tasks"][0])),
            lambda d: d["availability"].append(d["availability"][0]),
        ]
        for change in changes:
            candidate = deepcopy(self.data)
            change(candidate)
            self.path.write_text(json.dumps(candidate))
            with self.subTest(change=change), self.assertRaises(ValueError):
                load_data(self.path)

    def test_us11_failed_replace_keeps_old_file_and_cleans_temp(self):
        save_data(self.path, self.data)
        before = self.path.read_bytes()
        candidate = deepcopy(self.data)
        add_subject(candidate, "Neu")
        with patch(
            "persistence.writer.os.replace",
            side_effect=PermissionError("Test"),
        ):
            with self.assertRaises(PermissionError):
                save_data(self.path, candidate)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")), [])

    def test_us12_invalid_json_reports_line(self):
        self.path.write_text('{"subjects": [', encoding="utf-8")
        with self.assertRaises(ValueError) as context:
            load_data(self.path)
        self.assertIn("Zeile 1", str(context.exception))

    def test_us12_folder_instead_of_file(self):
        self.path.mkdir()
        with self.assertRaises(OSError):
            load_data(self.path)

    def test_us11_missing_folder_is_created(self):
        nested = Path(self.directory.name) / "neu" / "data.json"
        save_data(nested, self.data)
        self.assertEqual(load_data(nested), self.data)

    def test_us11_write_error_cleans_temp(self):
        with patch(
            "persistence.writer.os.fsync", side_effect=OSError("voll"),
        ):
            with self.assertRaises(OSError):
                save_data(self.path, self.data)
        self.assertFalse(self.path.exists())
        self.assertEqual(list(self.path.parent.glob("*.tmp")), [])

    def test_transaction_does_not_change_memory_on_write_failure(self):
        before = deepcopy(self.data)
        with patch("builtins.input", return_value="Neu"):
            with patch(
                "app.controller.save_data",
                side_effect=OSError("Schreibfehler"),
            ):
                with self.assertRaises(OSError):
                    apply_change("1", self.data, self.path)
        self.assertEqual(self.data, before)

    def test_start_aborts_for_corrupt_data(self):
        self.path.write_text("kaputt")
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(run(self.path), 1)
        self.assertIn("Start abgebrochen", output.getvalue())
        self.assertEqual(self.path.read_text(), "kaputt")

    def test_demo_does_not_overwrite_existing_file(self):
        self.path.write_text("Behalten")
        with redirect_stdout(StringIO()):
            code = main(["--demo", "--data", str(self.path)])
        self.assertEqual(code, 1)
        self.assertEqual(self.path.read_text(), "Behalten")

    def test_default_path_points_to_project_data_folder(self):
        project = Path(__file__).resolve().parents[1]
        with patch("app.controller.run", return_value=0) as runner:
            self.assertEqual(main([]), 0)
        runner.assert_called_once_with(
            project / "data" / "studyplanner_data.json"
        )

    def test_console_create_restart_and_complete(self):
        future = (date.today() + timedelta(days=2)).isoformat()
        inputs = ["abc", "1", "Python", "2", "Üben", "1", future,
                  "60", "2", "4", "5", "1", "6", "0"]
        output = StringIO()
        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output):
                self.assertEqual(run(self.path), 0)
        loaded = load_data(self.path)
        self.assertEqual(len(loaded["tasks"]), 1)
        self.assertTrue(loaded["tasks"][0]["completed"])
        self.assertIn("100.0 %", output.getvalue())
        with patch("builtins.input", side_effect=["4", "0"]):
            with redirect_stdout(output):
                self.assertEqual(run(self.path), 0)
        self.assertIn("Erledigt:", output.getvalue())

    def test_console_all_remaining_actions(self):
        save_data(self.path, demo_data())
        day = date.today().isoformat()
        inputs = [
            "3", "1", "Geändert", "", "", "", "",
            "7", day, "100", "8", "9", "1", "10", "0",
        ]
        output = StringIO()
        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output):
                self.assertEqual(run(self.path), 0)
        loaded = load_data(self.path)
        self.assertEqual(loaded["tasks"][0]["title"], "Geändert")
        self.assertEqual(loaded["tasks"][0]["subject"], "Programmieren")
        self.assertTrue(any(e["date"] == day for e in loaded["availability"]))

    def test_console_eof_discards_unfinished_action(self):
        with patch("builtins.input", side_effect=["1", EOFError]):
            with redirect_stdout(StringIO()):
                self.assertEqual(run(self.path), 0)
        self.assertFalse(self.path.exists())

    def test_fresh_process_and_restart(self):
        project = Path(__file__).resolve().parents[1]
        command = [sys.executable, str(project / "main.py"),
                   "--data", str(self.path)]
        first = subprocess.run(
            command, input="1\nInformatik\n0\n", text=True,
            capture_output=True, timeout=10,
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        second = subprocess.run(
            command, input="1\nINFORMATIK\n0\n", text=True,
            capture_output=True, timeout=10,
        )
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertIn("bereits vorhanden", second.stdout)
        self.assertEqual(load_data(self.path)["subjects"], ["Informatik"])


if __name__ == "__main__":
    unittest.main()
