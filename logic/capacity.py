"""US10: Fehlende Minuten prüfen, ohne einen Lernplan zu erstellen.

Es werden nur Restwerte und Warnungen berechnet. Kein Tagesplan oder
Lernblock wird erzeugt, ausgegeben oder gespeichert.
"""

from datetime import date


def deadline_order(task):
    """Für konkurrierende Aufgaben: Frist, höhere Priorität, kleinere ID."""
    return task["deadline"], -task["priority"], task["id"]


def calculate_shortfalls(data, today=None):
    """Liefert nur Engpässe; freie Minuten werden nicht doppelt gezählt.

    Eine unabhängige Summierung pro Aufgabe wäre falsch, weil mehrere
    Aufgaben dieselbe Tageskapazität benötigen können. Die Prüfung
    reduziert deshalb nur intern eine Kopie der verfügbaren Minuten.
    """
    today = date.today() if today is None else today
    remaining_capacity = {}
    for entry in data["availability"]:
        if date.fromisoformat(entry["date"]) >= today:
            remaining_capacity[entry["date"]] = entry["available_minutes"]
    open_tasks = [task for task in data["tasks"] if not task["completed"]]
    shortfalls = []
    for task in sorted(open_tasks, key=deadline_order):
        missing = task["estimated_minutes"]
        for day in sorted(remaining_capacity):
            if day > task["deadline"] or missing == 0:
                break
            usable = min(remaining_capacity[day], missing)
            remaining_capacity[day] -= usable
            missing -= usable
        if missing > 0:
            shortfalls.append({
                "task_id": task["id"], "missing_minutes": missing,
                "overdue": date.fromisoformat(task["deadline"]) < today,
            })
    return shortfalls
