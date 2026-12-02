# S07: python3 -m tests.course_checks.

from datetime import date

from app.controller import copy_data
from examples.sample_data import demo_data
from logic.availability import list_availability, set_availability
from logic.capacity import calculate_shortfalls
from logic.data_model import empty_data
from logic.progress import calculate_progress
from logic.tasks import add_subject, complete_task, create_task
from logic.tasks import edit_task, find_task, select_tasks
from logic.validation import iso_day, positive_int, validate_data
from persistence.storage import load_data, save_data


def task_data():
    # Erzeugt für jeden Test einen unabhängigen Ausgangszustand.
    data = empty_data()
    add_subject(data, "Programmieren")

    return data


def check_subjects():
    # US01: Bereinigung, doppelte und leere Fachnamen.
    data = empty_data()
    add_subject(data, "  Mathematik  ")

    assert data["subjects"] == ["Mathematik"]

    for name in ("mathematik", "", "   "):
        rejected = False

        try:
            add_subject(data, name)
        except ValueError:
            rejected = True

        assert rejected

    assert len(data["subjects"]) == 1


def check_create_and_edit():
    # US02/US03: IDs, Prüfung und unveränderter Status beim Bearbeiten.
    data = task_data()

    first = create_task(data, "Üben", "Programmieren", "2030-01-09", 120, 3)
    second = create_task(data, "Lesen", "Programmieren", "2030-01-08", 30, 1)

    assert first == 1 and second == 2 and data["next_task_id"] == 3

    before = copy_data(data)
    rejected = False

    try:
        edit_task(data, first, "Neu", "Programmieren", "2030-02-30", 60, 2)
    except ValueError:
        rejected = True

    assert rejected and data == before

    edit_task(data, first, "Funktionen", "Programmieren", "2030-01-10", 90, 2)

    assert find_task(data, first)["title"] == "Funktionen"
    assert not find_task(data, first)["completed"]

    rejected = False

    try:
        find_task(data, 999)
    except ValueError:
        rejected = True

    assert rejected


def check_invalid_tasks():
    # US02: Ungültige Aufgaben dürfen den Datenbestand nicht ändern.
    cases = [
        ("", "Programmieren", "2030-01-09", 30, 1),
        ("Üben", "Unbekannt", "2030-01-09", 30, 1),
        ("Üben", "Programmieren", "2030-02-30", 30, 1),
        ("Üben", "Programmieren", "2030-01-09", 0, 1),
        ("Üben", "Programmieren", "2030-01-09", 30, 4),
    ]

    for title, subject, deadline, minutes, priority in cases:
        data = task_data()
        rejected = False

        try:
            create_task(data, title, subject, deadline, minutes, priority)
        except ValueError:
            rejected = True

        assert rejected and data["tasks"] == []
        assert data["next_task_id"] == 1


def check_selection_and_progress():
    # US04/US05/US06/US09: Sortierung, Fachfilter und Fortschritt.
    data = task_data()
    add_subject(data, "Mathematik")

    first = create_task(data, "A", "Programmieren", "2030-01-09", 60, 1)
    second = create_task(data, "B", "Mathematik", "2030-01-08", 30, 2)

    assert select_tasks(data)[0]["id"] == second
    assert len(select_tasks(data, "Programmieren")) == 1

    complete_task(data, first)
    complete_task(data, first)

    assert find_task(data, first)["completed"]

    edit_task(data, first, "A neu", "Programmieren", "2030-01-09", 60, 1)

    assert find_task(data, first)["completed"]

    progress = calculate_progress(data)

    assert progress["total"] == 2 and progress["open"] == 1
    assert progress["completed"] == 1 and progress["percentage"] == 50
    assert calculate_progress(empty_data())["percentage"] == 0
    assert select_tasks(empty_data()) == []


def check_availability():
    # US07/US08: Ersetzen, Sortieren und ungültige Minuten.
    data = empty_data()

    set_availability(data, "2030-01-09", 60)
    set_availability(data, "2030-01-07", 30)
    set_availability(data, "2030-01-09", 90)

    before = copy_data(data)
    entries = list_availability(data)

    assert len(entries) == 2 and entries[0]["date"] == "2030-01-07"
    assert entries[1]["available_minutes"] == 90
    assert data == before

    rejected = False

    try:
        set_availability(data, "2030-01-07", -1)
    except ValueError:
        rejected = True

    assert rejected and data == before
    assert list_availability(empty_data()) == []


def check_shortfalls():
    # US10: Fristgrenze, historische Zeit und unveränderte Quelldaten.
    data = task_data()

    create_task(data, "Üben", "Programmieren", "2030-01-09", 120, 3)

    set_availability(data, "2030-01-06", 500)
    set_availability(data, "2030-01-07", 60)
    set_availability(data, "2030-01-08", 30)
    set_availability(data, "2030-01-10", 90)

    before = copy_data(data)
    result = calculate_shortfalls(data, date(2030, 1, 7))

    assert len(result) == 1 and result[0]["missing_minutes"] == 30
    assert data == before
    assert calculate_shortfalls(data, date(2030, 1, 7)) == result

    set_availability(data, "2030-01-09", 30)

    assert calculate_shortfalls(data, date(2030, 1, 7)) == []

    complete_task(data, 1)

    assert calculate_shortfalls(data, date(2030, 1, 10)) == []


def check_priority_and_overdue():
    # US10: Geteilte Kapazität, Priorität und überfällige Aufgaben.
    data = task_data()

    low = create_task(data, "Niedrig", "Programmieren", "2030-01-07", 60, 1)
    high = create_task(data, "Hoch", "Programmieren", "2030-01-07", 60, 3)

    set_availability(data, "2030-01-07", 60)

    result = calculate_shortfalls(data, date(2030, 1, 7))

    assert len(result) == 1 and result[0]["task_id"] == low

    result = calculate_shortfalls(data, date(2030, 1, 8))

    assert len(result) == 2 and result[0]["overdue"]
    assert result[0]["task_id"] == high
    assert result[0]["missing_minutes"] == 60
    assert calculate_shortfalls(empty_data(), date(2030, 1, 7)) == []


def check_storage():
    # US11/US12: JSON, beschädigte Datei und Schemafehler.
    path = "tests/data/roundtrip.json"
    data = task_data()

    task_id = create_task(data, "Übung", "Programmieren", "2030-01-09", 60, 2)
    complete_task(data, task_id)

    save_data(path, data)

    assert load_data(path) == data

    create_task(data, "Neu", "Programmieren", "2030-01-10", 30, 1)

    assert data["tasks"][1]["id"] == 2

    with open(path, "w", encoding="utf-8") as stream:
        stream.write("{kaputt")

    rejected = False

    try:
        load_data(path)
    except ValueError:
        rejected = True

    assert rejected

    with open(path, "r", encoding="utf-8") as stream:
        assert stream.read() == "{kaputt"

    save_data(path, data)

    data["next_task_id"] = 1
    rejected = False

    try:
        save_data(path, data)
    except ValueError:
        rejected = True

    assert rejected
    assert load_data(path)["next_task_id"] == 3


def check_seed_and_validation():
    # Seed-Daten, Kopien sowie ungültige Typen und Datumswerte.
    data = demo_data(date(2030, 1, 7))
    validate_data(data)

    assert len(data["subjects"]) == 4 and len(data["tasks"]) == 8
    assert len(data["availability"]) == 7
    assert calculate_progress(data)["percentage"] == 25

    copied = copy_data(data)
    copied["tasks"][0]["title"] = "Andere Aufgabe"

    assert data["tasks"][0]["title"] == "Python üben"

    for value in ("2030-02-30", "2030-1-01", "falsch"):
        rejected = False

        try:
            iso_day(value)
        except ValueError:
            rejected = True

        assert rejected

    assert iso_day("2028-02-29").day == 29

    rejected = False

    try:
        positive_int(True, "Minuten")
    except ValueError:
        rejected = True

    assert rejected

    data["tasks"][1]["id"] = data["tasks"][0]["id"]
    rejected = False

    try:
        validate_data(data)
    except ValueError:
        rejected = True

    assert rejected


def run_checks():
    # Führt neun Prüfgruppen mit assert aus.
    check_subjects()
    check_create_and_edit()
    check_invalid_tasks()
    check_selection_and_progress()
    check_availability()
    check_shortfalls()
    check_priority_and_overdue()
    check_storage()
    check_seed_and_validation()

    print("9 Prüfgruppen mit assert erfolgreich.")


run_checks()
