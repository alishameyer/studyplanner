# Daten laden, Menü steuern und Fehler verständlich anzeigen.

import json

from examples.sample_data import demo_data
from persistence.storage import load_data, save_data
from user_interface.cli import MUTATING_CHOICES, handle_change, handle_view
from user_interface.cli import read_choice, show_menu

DATA_FILE = "data/studyplanner_data.json"


def copy_data(data):
    # Kopiert die JSON-Daten mit den aus US09 bekannten Umwandlungen.
    text = json.dumps(data)

    return json.loads(text)


def load_or_seed(file_path):
    # Nur eine fehlende Datei löst das automatische Seeding aus.
    try:
        return load_data(file_path)

    except FileNotFoundError:
        data = demo_data()
        save_data(file_path, data)

        print("Neue Datendatei mit Beispieldaten erstellt.")

        return data


def apply_change(choice, data, file_path):
    # Übernimmt die Kopie erst nach erfolgreichem Speichern.
    working_data = copy_data(data)

    handle_change(choice, working_data)
    save_data(file_path, working_data)

    return working_data


def run(file_path):
    # Startfehler brechen ab (Bedienfehler führen zurück zum Menü).
    try:
        data = load_or_seed(file_path)

    except (ValueError, OSError, UnicodeError) as error:
        print(f"Start abgebrochen: {error}")
        print("Vorhandene ungültige Daten werden nicht überschrieben.")

        return 1

    print(f"Studyplanner | Daten: {file_path}")

    while True:
        try:
            show_menu()
            choice = read_choice()

            if choice == "0":
                print("Beendet. Erfolgreiche Änderungen sind gespeichert.")
                return 0

            elif choice in MUTATING_CHOICES:
                data = apply_change(choice, data, file_path)
                print("Änderung erfolgreich gespeichert.")

            elif not handle_view(choice, data):
                print("Ungültige Menüauswahl.")

        except (ValueError, OSError, UnicodeError) as error:
            print(f"Aktion abgebrochen: {error}")

        except (EOFError, KeyboardInterrupt):
            print("\nBeendet. Unvollständige Eingabe verworfen.")
            return 0


def main():
    # Startet mit der festen Datendatei aus dem Projektordner.
    return run(DATA_FILE)
