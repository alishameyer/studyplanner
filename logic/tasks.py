"""US01–US05 und US09: Fach- und Aufgabenlogik ohne Konsole/Dateien."""

from logic.validation import clean_text, iso_day, positive_int


def add_subject(data, name):
    """US01: Fügt einen eindeutigen Fachnamen hinzu."""
    name = clean_text(name, "Fachname")
    if any(item.casefold() == name.casefold() for item in data["subjects"]):
        raise ValueError("Dieses Fach ist bereits vorhanden.")
    data["subjects"].append(name)
    return name


def validate_task_fields(data, title, subject, deadline, minutes, priority):
    """Prüft alle veränderbaren Felder vor einer Änderung."""
    title = clean_text(title, "Titel")
    if subject not in data["subjects"]:
        raise ValueError("Bitte ein vorhandenes Fach wählen.")
    iso_day(deadline)
    positive_int(minutes, "Aufwand")
    positive_int(priority, "Priorität", 3)
    return {
        "title": title, "subject": subject, "deadline": deadline,
        "estimated_minutes": minutes, "priority": priority,
    }


def create_task(data, title, subject, deadline, minutes, priority):
    """
    US02: Erstellt eine Aufgabe; auch überfällige Fristen sind erlaubt.
    """
    fields = validate_task_fields(
        data, title, subject, deadline, minutes, priority
    )
    task_id = data["next_task_id"]
    task = dict(fields, id=task_id, completed=False)
    data["tasks"].append(task)
    data["next_task_id"] += 1
    return task_id


def find_task(data, task_id):
    """Sucht nach ID, nicht nach Listenposition."""
    positive_int(task_id, "Aufgaben-ID")
    for task in data["tasks"]:
        if task["id"] == task_id:
            return task
    raise ValueError("Keine Aufgabe mit dieser ID gefunden.")


def edit_task(data, task_id, title, subject, deadline, minutes, priority):
    """US03: Aktualisiert erst nach vollständiger Prüfung; ID bleibt."""
    task = find_task(data, task_id)
    fields = validate_task_fields(
        data, title, subject, deadline, minutes, priority
    )
    task.update(fields)


def complete_task(data, task_id):
    """
    US05: Setzt den Status; wiederholtes Erledigen ist unschädlich.
    """
    find_task(data, task_id)["completed"] = True


def task_order(task):
    """Sortierschlüssel: frühere Frist, danach kleinere ID."""
    return task["deadline"], task["id"]


def select_tasks(data, subject=None):
    """
    US04/US09: Gefilterte, sortierte Liste ohne Änderung der Quelle.
    """
    if subject is not None and subject not in data["subjects"]:
        raise ValueError("Unbekanntes Fach.")
    selected = [
        task for task in data["tasks"]
        if subject is None or task["subject"] == subject
    ]
    return sorted(selected, key=task_order)
