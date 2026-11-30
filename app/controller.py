"""
Ablaufsteuerung: Daten einlesen, Menü anzeigen, Auswahl ausführen.

Dieses Modul wird von main.py importiert und enthält deshalb keinen
eigenen Block "if __name__ == '__main__'". Gestartet wird nur über
main.py, damit es genau einen Startpunkt gibt.
"""

import argparse
from copy import deepcopy
from pathlib import Path

from config import DEFAULT_DATA_FILE, EXIT_CHOICE, MUTATING_CHOICES
from examples.sample_data import demo_data
from persistence.reader import load_data
from persistence.writer import save_data
from user_interface.cli import MENU, handle_change, handle_view

# Fehler, die eine Aktion abbrechen, das Programm aber weiterlaufen lassen.
# UnicodeError gehört zu ValueError, OSError umfasst alle Dateifehler.
ACTION_ERRORS = (ValueError, OSError)


def read_data(file_path):
    """
    Einlesen beim Start. Gibt die Daten zurück oder None bei einem Fehler.
    Eine beschädigte Datei wird nicht überschrieben.
    """
    try:
        data = load_data(file_path)
    except ACTION_ERRORS as error:
        print(f"Start abgebrochen: {error}")
        print("Die Datendatei wurde nicht überschrieben.")
        return None
    return data


def show_menu():
    """Menü anzeigen und die bereinigte Auswahl zurückgeben."""
    print(MENU)
    return input("Auswahl: ").strip()


def apply_change(choice, data, file_path):
    """
    Ändert zuerst eine Kopie und speichert sie.
    Schlägt die Eingabe oder das Speichern fehl, wird eine Exception
    ausgelöst und der Aufrufer behält den bisherigen Datenstand.
    """
    candidate = deepcopy(data)
    handle_change(choice, candidate)
    save_data(file_path, candidate)
    return candidate


def run(file_path):
    """
    Hauptschleife. Ladefehler brechen ab (Rückgabe 1),
    Bedienfehler führen zurück ins Hauptmenü.
    """
    data = read_data(file_path)
    if data is None:
        return 1
    print(f"Studyplanner | Daten: {file_path}")
    while True:
        try:
            choice = show_menu()
            # Eine einzige if/elif-Kette: Es trifft immer genau ein Fall zu.
            if choice == EXIT_CHOICE:
                print("Beendet. Erfolgreiche Änderungen sind gespeichert.")
                return 0
            elif choice in MUTATING_CHOICES:
                data = apply_change(choice, data, file_path)
                print("Änderung erfolgreich gespeichert.")
            elif not handle_view(choice, data):
                print("Ungültige Menüauswahl.")
        except ACTION_ERRORS as error:
            print(f"Aktion abgebrochen: {error}")
            print("Der bisherige Datenbestand bleibt erhalten.")
        except (EOFError, KeyboardInterrupt):
            print("\nBeendet. Nicht abgeschlossene Eingabe verworfen.")
            return 0


def create_demo_file(file_path):
    """--demo: legt Beispieldaten an, aber nur in einer neuen Datei."""
    if file_path.exists():
        print("Demo abgebrochen: Zieldatei existiert bereits.")
        return False
    try:
        save_data(file_path, demo_data())
    except ACTION_ERRORS as error:
        print(f"Demo konnte nicht angelegt werden: {error}")
        return False
    return True


def main(argv=None):
    """Startoptionen auswerten und die Hauptschleife starten."""
    parser = argparse.ArgumentParser(description="Studyplanner")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA_FILE)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)
    if args.demo and not create_demo_file(args.data):
        return 1
    return run(args.data)
