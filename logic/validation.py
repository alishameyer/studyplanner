"""
Alle Prüfregeln an einem Ort: für Konsoleneingaben, Geschäftslogik und
JSON-Dateien. Die Funktionen lesen und schreiben keine Dateien und
geben nichts aus; bei ungültigen Werten lösen sie ValueError aus.
"""

from datetime import date

from config import LIST_KEYS, MAX_PRIORITY, SCHEMA_VERSION


# ---------------------------------------------------------------------------
# Einzelne Werte
# ---------------------------------------------------------------------------

def clean_text(value, label):
    """Gibt einen bereinigten, nicht leeren einzeiligen Text zurück."""
    if not isinstance(value, str):
        raise ValueError(f"{label} muss Text sein.")
    result = value.strip()
    if not result or any(ord(char) < 32 for char in result):
        raise ValueError(f"{label} darf nicht leer oder mehrzeilig sein.")
    return result


def positive_int(value, label, maximum=None):
    """Prüft echte ganze Zahlen; bool zählt hier nicht als Zahl."""
    if type(value) is not int or value < 1:
        raise ValueError(f"{label} muss eine positive ganze Zahl sein.")
    if maximum is not None and value > maximum:
        raise ValueError(f"{label} darf höchstens {maximum} sein.")
    return value


def iso_day(value):
    """Prüft ein gültiges Datum in genau YYYY-MM-DD."""
    if not isinstance(value, str):
        raise ValueError("Datum muss Text im Format YYYY-MM-DD sein.")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as error:
        raise ValueError("Ungültiges Datum: YYYY-MM-DD verwenden.") from error
    if parsed.isoformat() != value:
        raise ValueError("Datum muss das Format YYYY-MM-DD haben.")
    return parsed


# ---------------------------------------------------------------------------
# Aufgaben (Eingabe über die Konsole)
# ---------------------------------------------------------------------------

def validate_task_fields(data, title, subject, deadline, minutes, priority):
    """Prüft alle veränderbaren Felder und gibt sie als Dictionary zurück."""
    title = clean_text(title, "Titel")
    if subject not in data["subjects"]:
        raise ValueError("Bitte ein vorhandenes Fach wählen.")
    iso_day(deadline)
    positive_int(minutes, "Aufwand")
    positive_int(priority, "Priorität", MAX_PRIORITY)
    return {
        "title": title, "subject": subject, "deadline": deadline,
        "estimated_minutes": minutes, "priority": priority,
    }


# ---------------------------------------------------------------------------
# Gesamter Datenbestand (Inhalt der JSON-Datei)
# ---------------------------------------------------------------------------

def validate_data(data):
    """Prüft auch Beziehungen; gültiges JSON allein reicht nicht aus."""
    validate_structure(data)
    validate_subjects(data["subjects"])
    ids = set()
    for task in data["tasks"]:
        validate_task(task, data["subjects"], ids)
    next_id = positive_int(data.get("next_task_id"), "next_task_id")
    if next_id <= max(ids, default=0):
        raise ValueError("next_task_id muss grösser als vorhandene IDs sein.")
    validate_availability(data["availability"])


def validate_structure(data):
    """Prüft Grundform: Dictionary, Dateiversion und die drei Listen."""
    if not isinstance(data, dict):
        raise ValueError("Die Datei muss ein JSON-Objekt enthalten.")
    if type(data.get("schema_version")) is not int:
        raise ValueError("schema_version muss eine ganze Zahl sein.")
    if data["schema_version"] != SCHEMA_VERSION:
        raise ValueError("Nicht unterstützte Dateiversion.")
    for key in LIST_KEYS:
        if not isinstance(data.get(key), list):
            raise ValueError(f"{key} muss eine Liste sein.")


def validate_subjects(names):
    """Fachnamen: bereinigter Text und ohne Duplikate (Gross/klein egal)."""
    normalized = [clean_text(name, "Fachname") for name in names]
    if normalized != names:
        raise ValueError("Fachnamen enthalten äussere Leerzeichen.")
    if len({name.casefold() for name in names}) != len(names):
        raise ValueError("Doppelte Fachnamen in der Datei.")


def validate_task(task, subjects, ids):
    """Prüft eine gespeicherte Aufgabe und registriert ihre ID."""
    if not isinstance(task, dict):
        raise ValueError("Aufgabe muss ein Objekt sein.")
    task_id = positive_int(task.get("id"), "Aufgaben-ID")
    if task_id in ids:
        raise ValueError("Doppelte Aufgaben-ID in der Datei.")
    ids.add(task_id)
    clean_text(task.get("title"), "Titel")
    if task.get("subject") not in subjects:
        raise ValueError("Eine Aufgabe verweist auf ein unbekanntes Fach.")
    iso_day(task.get("deadline"))
    positive_int(task.get("estimated_minutes"), "Aufwand")
    positive_int(task.get("priority"), "Priorität", MAX_PRIORITY)
    if type(task.get("completed")) is not bool:
        raise ValueError("completed muss true oder false sein.")


def validate_availability(entries):
    """Lernzeiten: gültiges Datum, positive Minuten, jedes Datum nur einmal."""
    days = set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("Lernzeiteintrag muss ein Objekt sein.")
        day = entry.get("date")
        iso_day(day)
        positive_int(entry.get("available_minutes"), "Lernminuten")
        if day in days:
            raise ValueError("Doppelte Lernzeitdaten in der Datei.")
        days.add(day)


def reject_duplicate_keys(pairs):
    """
    Hilfe für json.load: Verhindert, dass doppelte JSON-Schlüssel
    still überschrieben werden.
    """
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Doppelter JSON-Schlüssel: {key}")
        result[key] = value
    return result
