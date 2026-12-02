# Verfügbare Lernminuten pro Datum erfassen und sortieren.

from logic.validation import iso_day, positive_int


def set_availability(data, day, minutes):
    # US07: Ein erneuter Eintrag für denselben Tag ersetzt den Wert.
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


def list_availability(data):
    # US08: Gibt Einträge chronologisch ohne Änderung zurück.
    days = []

    for entry in data["availability"]:
        days.append(entry["date"])

    days.sort()

    entries = []

    for day in days:
        for entry in data["availability"]:
            if entry["date"] == day:
                entries.append(entry)

    return entries
