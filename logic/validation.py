# Gemeinsame Prüfungen für Eingaben und gespeicherte Daten.

from datetime import date


def clean_text(value, label):
    # Prüft Text und entfernt äussere Leerzeichen.
    if type(value) != str:
        raise ValueError(f"{label} muss Text sein.")

    value = value.strip()

    if value == "" or "\n" in value or "\r" in value or "\t" in value:
        raise ValueError(f"{label} darf nicht leer oder mehrzeilig sein.")

    return value


def positive_int(value, label, maximum=None):
    # Prüft positive ganze Zahlen und optional eine Obergrenze.
    if type(value) != int or value < 1:
        raise ValueError(f"{label} muss eine positive ganze Zahl sein.")

    if maximum is not None and value > maximum:
        raise ValueError(f"{label} darf höchstens {maximum} sein.")

    return value


def iso_day(value):
    # Prüft ein gültiges Datum im Format YYYY-MM-DD.
    if type(value) != str:
        raise ValueError("Datum muss Text sein.")

    try:
        day = date.fromisoformat(value)
    except ValueError:
        raise ValueError("Ungültiges Datum. Format: YYYY-MM-DD.")

    if day.isoformat() != value:
        raise ValueError("Datum muss das Format YYYY-MM-DD haben.")

    return day


def validate_task_fields(data, title, subject, deadline, minutes, priority):
    # Prüft Aufgabenfelder und gibt den bereinigten Titel zurück.
    title = clean_text(title, "Titel")

    if subject not in data["subjects"]:
        raise ValueError("Bitte ein vorhandenes Fach wählen.")

    iso_day(deadline)
    positive_int(minutes, "Aufwand")
    positive_int(priority, "Priorität", 3)

    return title


def validate_task(task, data, ids):
    # Prüft eine gespeicherte Aufgabe und ihre eindeutige ID.
    if type(task) != dict:
        raise ValueError("Eine Aufgabe muss ein Dictionary sein.")

    task_id = positive_int(task.get("id"), "Aufgaben-ID")

    if task_id in ids:
        raise ValueError("Doppelte Aufgaben-ID.")

    ids.append(task_id)

    validate_task_fields(
        data,
        task.get("title"),
        task.get("subject"),
        task.get("deadline"),
        task.get("estimated_minutes"),
        task.get("priority"),
    )

    if type(task.get("completed")) != bool:
        raise ValueError("Der Aufgabenstatus muss True oder False sein.")


def validate_data(data):
    # Prüft den gesamten Datenbestand und seine Beziehungen.
    if type(data) != dict:
        raise ValueError("Die Datei muss ein JSON-Objekt enthalten.")

    if type(data.get("schema_version")) != int:
        raise ValueError("Die Dateiversion muss eine ganze Zahl sein.")

    if data["schema_version"] != 1:
        raise ValueError("Unbekannte Dateiversion.")

    for key in ("subjects", "tasks", "availability"):
        if type(data.get(key)) != list:
            raise ValueError(f"{key} muss eine Liste sein.")

    names = []

    for name in data["subjects"]:
        cleaned = clean_text(name, "Fachname")

        if name != cleaned:
            raise ValueError(
                f"Fachname enthält äussere Leerzeichen: {name}"
            )

        if name.lower() in names:
            raise ValueError(f"Doppelter Fachname: {name}")

        names.append(name.lower())

    ids = []

    for task in data["tasks"]:
        validate_task(task, data, ids)

    next_id = positive_int(
        data.get("next_task_id"),
        "Nächste Aufgaben-ID",
    )

    for task_id in ids:
        if next_id <= task_id:
            raise ValueError("Der ID-Zähler ist zu klein.")

    days = []

    for entry in data["availability"]:
        if type(entry) != dict:
            raise ValueError("Ein Lernzeiteintrag muss ein Dictionary sein.")

        day = entry.get("date")
        iso_day(day)

        positive_int(entry.get("available_minutes"), "Lernminuten")

        if day in days:
            raise ValueError("Ein Datum kommt bei Lernzeiten doppelt vor.")

        days.append(day)
