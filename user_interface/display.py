"""
Lesbare deutsche Konsolenausgaben; keine Änderungen an Projektdaten.
"""

from datetime import date

from logic.availability import list_availability
from logic.progress import calculate_progress
from logic.tasks import select_tasks

WEEKDAYS = (
    "Montag", "Dienstag", "Mittwoch", "Donnerstag",
    "Freitag", "Samstag", "Sonntag",
)
PRIORITIES = {1: "niedrig", 2: "mittel", 3: "hoch"}


def format_date(value):
    """ISO-Datum in Datum mit deutschem Wochentag umwandeln."""
    day = date.fromisoformat(value)
    return f"{day:%d.%m.%Y} ({WEEKDAYS[day.weekday()]})"


def show_tasks(data, subject=None):
    """US04/US09: Gleiche Übersicht für alle oder nur ein Fach."""
    selected = select_tasks(data, subject)
    if not selected:
        print("Keine Aufgaben für diese Auswahl vorhanden.")
        return
    for completed, label in ((False, "Offen"), (True, "Erledigt")):
        print(f"\n{label}:")
        group = [task for task in selected if task["completed"] == completed]
        if not group:
            print("  Keine Aufgaben.")
        for task in group:
            print(
                f"  ID {task['id']}: {task['title']} | {task['subject']}\n"
                f"    Frist: {format_date(task['deadline'])} | "
                f"{task['estimated_minutes']} Min. | "
                f"Priorität: {PRIORITIES[task['priority']]}"
            )


def show_availability(data):
    """
    US08: Alle erfassten Tageskapazitäten, inklusive historischer Werte.
    """
    entries = list_availability(data)
    if not entries:
        print("Noch keine Lernzeiten erfasst.")
        return
    for entry in entries:
        label = format_date(entry["date"])
        print(f"{label}: {entry['available_minutes']} Min.")
    print(f"Gesamt: {sum(e['available_minutes'] for e in entries)} Min.")


def show_progress(data):
    """US06: US06: Aufgabenanzahl und Anteil erledigter Aufgaben ausgeben."""
    result = calculate_progress(data)
    print(
        f"Gesamt: {result['total']} | Offen: {result['open']} | "
        f"Erledigt: {result['completed']}\n"
        f"Fortschritt: {result['percentage']:.1f} %"
    )


def show_shortfalls(data, shortfalls):
    """US10: Nur betroffene Aufgaben und fehlende Minuten anzeigen."""
    print("\nZeitmangel bei offenen Aufgaben:")
    if not shortfalls:
        print("Kein Zeitmangel erkannt.")
        return
    tasks = {task["id"]: task for task in data["tasks"]}
    for item in shortfalls:
        task = tasks[item["task_id"]]
        label = "ÜBERFÄLLIG" if item["overdue"] else "Zu wenig Lernzeit"
        print(
            f"{label}: {task['title']} | "
            f"Frist {format_date(task['deadline'])} | "
            f"{item['missing_minutes']} Min. fehlen"
        )
