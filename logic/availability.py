"""US07/US08: Lernzeiten pro Tag erfassen und sortiert auflisten."""

from logic.validation import iso_day, positive_int


def set_availability(data, day, minutes):
    """US07: Neuer Tag wird ergänzt, ein vorhandener Tag überschrieben."""
    iso_day(day)
    positive_int(minutes, "Lernminuten")

    for entry in data["availability"]:
        if entry["date"] == day:
            entry["available_minutes"] = minutes
            return

    data["availability"].append({
        "date": day,
        "available_minutes": minutes,
    })


def availability_order(entry):
    """Sortierschlüssel: Datum."""
    return entry["date"]


def list_availability(data):
    """US08: Lernzeiten nach Datum sortiert, ohne die Quelle zu ändern."""
    return sorted(data["availability"], key=availability_order)
