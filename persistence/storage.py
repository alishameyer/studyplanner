"""
US11/US12: Datenbestand laden und speichern.

Dieses Modul entscheidet, WANN und WIE gespeichert wird: Daten prüfen,
Ordner anlegen, temporäre Datei schreiben lassen und gegen die echte
Datei austauschen. Den eigentlichen Dateizugriff (Lesen/Schreiben)
übernimmt persistence/file_io.py, die Prüfregeln logic/validation.py.
Ausgeben (print) macht der Controller.
"""

import os
from pathlib import Path

from config import LIST_KEYS, SCHEMA_VERSION
from logic.validation import validate_data
from persistence.file_io import read_json, write_temporary_file


def empty_data():
    """Liefert bei jedem Aufruf einen neuen, leeren Datenbestand."""
    data = {"schema_version": SCHEMA_VERSION, "next_task_id": 1}
    for key in LIST_KEYS:
        data[key] = []
    return data


def load_data(file_path):
    """
    Lädt und prüft die Datendatei.
    Nur eine fehlende Datei ergibt leere Daten (erster Start).
    Jeder andere Fehler wird gemeldet, damit eine beschädigte Datei
    nicht unbemerkt durch leere Daten ersetzt wird.
    """
    try:
        data = read_json(Path(file_path))
    except FileNotFoundError:
        return empty_data()
    else:
        # Wird nur ausgeführt, wenn das Lesen ohne Exception geklappt hat.
        validate_data(data)
        return data


# Warum zuerst eine temporäre Datei?
# Würden wir die Datendatei direkt mit "w" öffnen, wäre sie sofort leer.
# Bricht das Schreiben dann ab (z. B. Festplatte voll, Programmabsturz),
# wären alle Daten verloren. Deshalb schreiben wir zuerst in eine
# temporäre Datei im selben Ordner. Erst wenn diese vollständig ist,
# tauscht os.replace sie in einem Schritt gegen die echte Datei aus.
# Die alte Datei ist also entweder ganz alt oder ganz neu, nie halb.
def save_data(file_path, data):
    """Prüft die Daten und ersetzt die Datei erst nach erfolgreichem Schreiben."""
    validate_data(data)
    path = Path(file_path)
    create_folder(path.parent)
    temporary = write_temporary_file(path, data)
    try:
        replace_file(temporary, path)
    finally:
        # Nach Erfolg existiert die temporäre Datei nicht mehr (sie wurde
        # umbenannt); nach einem Fehler wird sie hier aufgeräumt.
        temporary.unlink(missing_ok=True)


def create_folder(folder):
    """Legt den Datenordner an, falls er fehlt."""
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except PermissionError as error:
        raise PermissionError(
            f"Keine Berechtigung, den Ordner {folder} anzulegen."
        ) from error
    except FileExistsError as error:
        raise OSError(f"{folder} existiert, ist aber kein Ordner.") from error


def replace_file(temporary, path):
    """Tauscht die fertige temporäre Datei gegen die echte Datendatei aus."""
    try:
        os.replace(temporary, path)
    except PermissionError as error:
        raise PermissionError(
            f"Keine Berechtigung, {path} zu ersetzen "
            "(ist die Datei geöffnet oder schreibgeschützt?)."
        ) from error
    except IsADirectoryError as error:
        raise OSError(f"{path} ist ein Ordner, keine Datei.") from error
    except OSError as error:
        raise OSError(f"{path} konnte nicht ersetzt werden: {error}") from error
