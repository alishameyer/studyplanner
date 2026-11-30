"""
Zentrale Konstanten des Studyplanners.

Alle festen Werte stehen hier genau einmal (S03/S06: Konstanten in
GROSSBUCHSTABEN, Dictionaries für zusammengehörige Werte). Die übrigen
Module importieren sie, statt Zahlen und Texte mehrfach zu schreiben.
Ändert sich ein Wert, muss er nur an dieser Stelle angepasst werden.
"""

from pathlib import Path

# Dateien und Datenformat
PROJECT_FOLDER = Path(__file__).resolve().parent
DEFAULT_DATA_FILE = PROJECT_FOLDER / "data" / "studyplanner_data.json"
FILE_ENCODING = "utf-8"
SCHEMA_VERSION = 1
LIST_KEYS = ("subjects", "tasks", "availability")

# Prioritäten: Zahl in der Datei -> Text in der Konsole
PRIORITIES = {1: "niedrig", 2: "mittel", 3: "hoch"}
MAX_PRIORITY = max(PRIORITIES)

# Menü: Auswahl -> Beschriftung (Reihenfolge = Anzeige-Reihenfolge)
MENU_OPTIONS = {
    "1": "Fach erfassen",
    "2": "Aufgabe erfassen",
    "3": "Aufgabe bearbeiten",
    "4": "Aufgaben anzeigen",
    "5": "Aufgabe erledigen",
    "6": "Fortschritt anzeigen",
    "7": "Lernzeit erfassen",
    "8": "Lernzeiten anzeigen",
    "9": "Aufgaben nach Fach filtern",
    "10": "Zeitmangel erkennen",
    "0": "Beenden",
}
EXIT_CHOICE = "0"
# Diese Auswahlen verändern Daten und werden danach gespeichert.
# Löschen gibt es bewusst nicht: Erledigte Aufgaben bleiben als
# "erledigt" erhalten, damit der Fortschritt nachvollziehbar bleibt.
MUTATING_CHOICES = {"1", "2", "3", "5", "7"}

WEEKDAYS = (
    "Montag", "Dienstag", "Mittwoch", "Donnerstag",
    "Freitag", "Samstag", "Sonntag",
)
