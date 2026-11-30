"""Einfache Funktionsprüfungen wie in S07: python3 -m tests.courses_checks."""

from datetime import date

from logic.availability import set_availability
from logic.capacity import calculate_shortfalls
from logic.progress import calculate_progress
from logic.tasks import add_subject, create_task, complete_task, select_tasks
from persistence.storage import empty_data


def check_normal_case():
    """Normalfall: erfassen, filtern und anschliessend erledigen."""
    data = empty_data()
    add_subject(data, "Python")
    task_id = create_task(data, "Üben", "Python", "2030-01-09", 120, 2)
    assert len(select_tasks(data, "Python")) == 1
    assert calculate_progress(data)["percentage"] == 0
    complete_task(data, task_id)
    assert calculate_progress(data)["percentage"] == 100


def check_boundary_case():
    """Randfall: keine Aufgaben bedeutet null Prozent statt Divisionfehler."""
    result = calculate_progress(empty_data())
    assert result["total"] == 0
    assert result["percentage"] == 0


def check_invalid_case():
    """Ungültiger Fall: Ein leerer Fachname wird nicht übernommen."""
    data = empty_data()
    rejected = False
    try:
        add_subject(data, "   ")
    except ValueError:
        rejected = True
    assert rejected
    assert data["subjects"] == []


def check_deadline_example():
    """120 Minuten Bedarf, 90 vor Frist: genau 30 fehlen."""
    today = date(2030, 1, 7)
    data = empty_data()
    add_subject(data, "Python")
    create_task(data, "Üben", "Python", "2030-01-09", 120, 2)
    set_availability(data, "2030-01-07", 60)
    set_availability(data, "2030-01-08", 30)
    set_availability(data, "2030-01-10", 90)
    shortfalls = calculate_shortfalls(data, today)
    assert shortfalls[0]["missing_minutes"] == 30
    assert data["availability"][0]["available_minutes"] == 60


def main():
    """Aufruf aller vier Prüfbeispiele aus dem Projektordner."""
    check_normal_case()
    check_boundary_case()
    check_invalid_case()
    check_deadline_example()
    print("4 Unterrichts-Prüfbeispiele mit assert erfolgreich.")


if __name__ == "__main__":
    main()
