# Fächer und Aufgaben verwalten, ohne Konsole oder Dateizugriff.

from datetime import date

from logic.data_model import task_record
from logic.validation import clean_text, positive_int, validate_task_fields, iso_day


def add_subject(data, name):
    # US01: Erfasst einen nicht leeren, eindeutigen Fachnamen.
    name = clean_text(name, "Fachname")

    for subject in data["subjects"]:
        if subject.lower() == name.lower():
            raise ValueError("Dieses Fach ist bereits vorhanden.")

    data["subjects"].append(name)

    return name


def create_task(data, title, subject, deadline, minutes, priority):
    # US02: Erstellt eine offene Aufgabe und gibt ihre ID zurück.
    title = validate_task_fields(
        data, title, subject, deadline, minutes, priority
    )

    if iso_day(deadline) < date.today():
        raise ValueError("Die Frist darf nicht in der Vergangnheit liegen.")

    task_id = data["next_task_id"]

    task = task_record(
        task_id, title, subject, deadline, minutes, priority
    )

    data["tasks"].append(task)
    data["next_task_id"] += 1

    return task_id


def find_task(data, task_id):
    # Sucht eine Aufgabe anhand ihrer festen ID.
    positive_int(task_id, "Aufgaben-ID")

    for task in data["tasks"]:
        if task["id"] == task_id:
            return task

    raise ValueError("Keine Aufgabe mit dieser ID gefunden.")


def edit_task(data, task_id, title, subject, deadline, minutes, priority):
    # US03: Bearbeitet geprüfte Felder; ID und Status bleiben erhalten.
    task = find_task(data, task_id)

    title = validate_task_fields(
        data, title, subject, deadline, minutes, priority
    )

    task["title"] = title
    task["subject"] = subject
    task["deadline"] = deadline
    task["estimated_minutes"] = minutes
    task["priority"] = priority


def complete_task(data, task_id):
    # US05: Markiert eine vorhandene Aufgabe als erledigt.
    task = find_task(data, task_id)
    task["completed"] = True


def select_tasks(data, subject=None):
    # US04/US09: Filtert Aufgaben und sortiert nach Frist und ID.
    if subject is not None and subject not in data["subjects"]:
        raise ValueError("Unbekanntes Fach.")

    order = []

    for task in data["tasks"]:
        if subject is None or task["subject"] == subject:
            order.append((task["deadline"], task["id"]))

    order.sort()

    selected = []

    for deadline, task_id in order:
        selected.append(find_task(data, task_id))

    return selected
