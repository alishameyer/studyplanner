# US10: Zeitengpässe berechnen.

from datetime import date
from logic.tasks import find_task


def calculate_shortfalls(data, today=None):
    # Prüft offene Aufgaben (dieselben Minuten zählen nur einmal).
    if today is None:
        today = date.today()

    today_text = today.isoformat()
    remaining = {}

    for entry in data["availability"]:
        if entry["date"] >= today_text:
            remaining[entry["date"]] = entry["available_minutes"]

    days = sorted(remaining)
    order = []

    for task in data["tasks"]:
        if not task["completed"]:
            order.append((task["deadline"], -task["priority"], task["id"]))

    order.sort()

    shortfalls = []

    for deadline, priority, task_id in order:
        task = find_task(data, task_id)
        missing = task["estimated_minutes"]

        for day in days:
            if day <= deadline and missing > 0:
                used = min(remaining[day], missing)
                remaining[day] -= used
                missing -= used

        if missing > 0:
            shortfalls.append({
                "task_id": task_id,
                "missing_minutes": missing,
                "overdue": deadline < today_text,
            })

    return shortfalls
