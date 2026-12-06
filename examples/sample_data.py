# Erzeugt aktuelle Beispieldaten für den ersten Start.

from datetime import date, timedelta

from logic.availability import set_availability
from logic.data_model import empty_data
from logic.tasks import add_subject, complete_task, create_task


def demo_data(today=None):
    # Erstellt vier Fächer, acht Aufgaben und sieben Lernzeiteinträge.
    if today is None:
        today = date.today()

    data = empty_data()

    for subject in ("Programmieren", "Mathematik", "Digital Business",
                    "Principles of Management"):
        add_subject(data, subject)

    examples = [
        ("Python üben", "Programmieren", 2, 120, 3, False),
        ("Listen wiederholen", "Programmieren", 2, 60, 1, False),
        ("Gleichungen lösen", "Mathematik", 1, 60, 2, False),
        ("Datenarchitektur lesen", "Digital Business", 4, 90, 2, False),
        ("Alte Übung", "Mathematik", -1, 30, 2, False),
        ("Projekt erklären", "Programmieren", 6, 300, 3, False),
        ("Mathe-Quiz", "Mathematik", 1, 20, 1, True),
        ("Variablen üben", "Programmieren", 1, 30, 1, True),
    ]

    for title, subject, offset, minutes, priority, completed in examples:
        deadline = (today + timedelta(days=offset)).isoformat()

        if offset < 0:
            task_id = create_task(
                data, title, subject, today.isoformat(), minutes, priority
            )
            data["tasks"][-1]["deadline"] = deadline
        else:
            task_id = create_task(
                data, title, subject, deadline, minutes, priority
            )

        if completed:
            complete_task(data, task_id)

    minutes_per_day = [60, 30, 30, 60, 30, 60, 30]

    for offset in range(len(minutes_per_day)):
        day = (today + timedelta(days=offset)).isoformat()

        set_availability(data, day, minutes_per_day[offset])

    return data
