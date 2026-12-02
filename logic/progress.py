# Aufgabenbezogenen Fortschritt berechnen, ohne etwas auszugeben.

def calculate_progress(data):
    # Gibt Gesamtzahl, offene und erledigte Aufgaben sowie Prozent zurück.
    total = len(data["tasks"])
    completed = 0

    for task in data["tasks"]:
        if task["completed"]:
            completed += 1

    percentage = 0

    if total > 0:
        percentage = completed / total * 100

    return {
        "total": total,
        "open": total - completed,
        "completed": completed,
        "percentage": percentage,
    }
