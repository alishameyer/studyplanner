# Konsolenausgaben ohne Änderungen aan den Daten.

from datetime import date

from logic.availability import list_availability
from logic.progress import calculate_progress
from logic.tasks import find_task, select_tasks

WEEKDAYS = (
    "Montag", "Dienstag", "Mittwoch", "Donnerstag",
    "Freitag", "Samstag", "Sonntag",
)

PRIORITIES = {1: "niedrig", 2: "mittel", 3: "hoch"}


def format_date(value):
    # Zeigt das Datum mit deutschem Wochentag.
    day = date.fromisoformat(value)

    return f"{day:%d.%m.%Y} ({WEEKDAYS[day.weekday()]})"


def show_tasks(data, subject=None):
    # US04/US09: Zeigt alle oder nach Fach gefilterte Aufgaben.
    tasks = select_tasks(data, subject)

    if not tasks:
        print("Keine Aufgaben für diese Auswahl vorhanden.")
        return

    for completed, heading in ((False, "Offen"), (True, "Erledigt")):
        print(f"\n{heading}:")
        found = False

        for task in tasks:
            if task["completed"] == completed:
                found = True

                print(
                    f"ID {task['id']}: {task['title']} | {task['subject']}"
                )

                print(
                    f"  Frist: {format_date(task['deadline'])} | "
                    f"{task['estimated_minutes']} Min. | "
                    f"Priorität: {PRIORITIES[task['priority']]}"
                )

        if not found:
            print("Keine Aufgaben.")


def show_availability(data):
    # US08: Zeigt alle erfassten Lernzeiten und ihre Summe.
    entries = list_availability(data)

    if not entries:
        print("Noch keine Lernzeiten erfasst.")
        return

    total = 0

    for entry in entries:
        print(
            f"{format_date(entry['date'])}: "
            f"{entry['available_minutes']} Min."
        )

        total += entry["available_minutes"]

    print(f"Gesamt: {total} Min.")


def show_progress(data):
    # US06: Gibt berechnete Aufgabenanzahlen und Prozentwerte aus.
    result = calculate_progress(data)

    print(f"Gesamt: {result['total']} | Offen: {result['open']}")
    print(f"Erledigt: {result['completed']}")
    print(f"Fortschritt: {result['percentage']:.1f} %")


def show_shortfalls(data, shortfalls):
    # US10: Zeigt Titel, Frist und fehlende Minuten pro Engpass.
    if not shortfalls:
        print("Kein Zeitmangel erkannt.")
        return

    for item in shortfalls:
        task = find_task(data, item["task_id"])
        label = "Zu wenig Lernzeit"

        if item["overdue"]:
            label = "ÜBERFÄLLIG"

        print(
            f"{label}: {task['title']} | "
            f"Frist: {format_date(task['deadline'])} | "
            f"Fehlend: {item['missing_minutes']} Min."
        )
