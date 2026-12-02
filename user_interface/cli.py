# Eingaben sammeln und an die Fachfunktionen übergeben.

from logic.availability import set_availability
from logic.capacity import calculate_shortfalls
from logic.tasks import add_subject, complete_task, create_task
from logic.tasks import edit_task, find_task
from user_interface.display import show_availability, show_progress
from user_interface.display import show_shortfalls, show_tasks

MUTATING_CHOICES = ("1", "2", "3", "5", "7")

MENU = """
1  Fach erfassen                 2  Aufgabe erfassen
3  Aufgabe bearbeiten            4  Aufgaben anzeigen
5  Aufgabe erledigen             6  Fortschritt anzeigen
7  Lernzeit erfassen             8  Lernzeiten anzeigen
9  Aufgaben nach Fach filtern   10  Zeitmangel erkennen
0  Beenden
"""


def show_menu():
    # Gibt das Hauptmenü aus.
    print(MENU)


def read_choice():
    # Liest eine Menüauswahl (die Steuerung prüft sie anschliessend).
    return input("Auswahl: ").strip()


def ask_int(prompt, current=None):
    # Wandelt eine Eingabe um (Enter behält einen vorhandenen Wert).
    text = input(prompt).strip()

    if text == "" and current is not None:
        return current

    try:
        return int(text)
    except ValueError:
        raise ValueError("Bitte eine ganze Zahl eingeben.")


def ask_text(prompt, current=None):
    # Liest Text (beim Bearbeiten behält Enter den bisherigen Wert).
    text = input(prompt).strip()

    if text == "" and current is not None:
        return current

    return text


def choose_subject(data, current=None):
    # Lässt eines der vorhandenen Fächer auswählen.
    if not data["subjects"]:
        raise ValueError("Bitte zuerst ein Fach erfassen.")

    for index in range(len(data["subjects"])):
        print(f"{index + 1}: {data['subjects'][index]}")

    text = input("Fachnummer (beim Bearbeiten: Enter behält): ").strip()

    if text == "" and current is not None:
        return current

    try:
        index = int(text) - 1
    except ValueError:
        raise ValueError("Ungültige Fachnummer.")

    if index < 0 or index >= len(data["subjects"]):
        raise ValueError("Ungültige Fachnummer.")

    return data["subjects"][index]


def task_fields(data, task=None):
    # Sammelt alle Angaben, bevor die Aufgabe verändert wird.
    if task is None:
        task = {}
    else:
        print("Enter behält den bisherigen Wert:")
        print(task)

    title = ask_text("Titel: ", task.get("title"))
    subject = choose_subject(data, task.get("subject"))
    deadline = ask_text("Frist (YYYY-MM-DD): ", task.get("deadline"))
    minutes = ask_int("Aufwand in Minuten: ", task.get("estimated_minutes"))
    priority = ask_int("Priorität (1 bis 3): ", task.get("priority"))

    return title, subject, deadline, minutes, priority


def handle_change(choice, data):
    # Bearbeitet eine Auswahl, die den Datenbestand verändert.
    if choice == "1":
        add_subject(data, input("Neuer Fachname: "))

    elif choice == "2":
        title, subject, deadline, minutes, priority = task_fields(data)
        create_task(data, title, subject, deadline, minutes, priority)

    elif choice == "3":
        task_id = ask_int("Aufgaben-ID: ")
        task = find_task(data, task_id)

        title, subject, deadline, minutes, priority = task_fields(data, task)

        edit_task(data, task_id, title, subject, deadline, minutes, priority)

    elif choice == "5":
        complete_task(data, ask_int("Aufgaben-ID: "))

    elif choice == "7":
        day = input("Datum (YYYY-MM-DD): ").strip()
        minutes = ask_int("Verfügbare Minuten: ")

        set_availability(data, day, minutes)


def handle_view(choice, data):
    # Gibt True für bekannte Anzeigeoptionen zurück.
    if choice == "4":
        show_tasks(data)

    elif choice == "6":
        show_progress(data)

    elif choice == "8":
        show_availability(data)

    elif choice == "9":
        subject = choose_subject(data)
        show_tasks(data, subject)

    elif choice == "10":
        shortfalls = calculate_shortfalls(data)
        show_shortfalls(data, shortfalls)

    else:
        return False

    return True
