"""
US11: Datenbestand sicher in die JSON-Datei schreiben (Ausgabe).

Dieses Modul schreibt die Datendatei. Vor dem Schreiben werden die Daten
mit logic/validation.py geprüft. Fehler werden als ValueError oder
OSError mit verständlicher Meldung weitergegeben; ausgeben (print)
macht der Controller.
"""

import json
import os
import tempfile
from pathlib import Path

from config import FILE_ENCODING
from logic.validation import validate_data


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


def write_temporary_file(path, data):
    """
    Schreibt die Daten in eine temporäre Datei neben der Zieldatei und
    gibt deren Pfad zurück. Bei einem Fehler wird sie wieder gelöscht.
    """
    try:
        outfile = tempfile.NamedTemporaryFile(
            mode="w", encoding=FILE_ENCODING, dir=path.parent,
            prefix=f".{path.name}.", suffix=".tmp", delete=False,
        )
    except PermissionError as error:
        raise PermissionError(
            f"Keine Schreibrechte im Ordner {path.parent}."
        ) from error
    except OSError as error:
        raise OSError(
            f"Temporäre Datei konnte nicht angelegt werden: {error}"
        ) from error

    temporary = Path(outfile.name)
    try:
        with outfile:
            json.dump(data, outfile, ensure_ascii=False, indent=2)
            outfile.write("\n")
            # flush + fsync: Daten wirklich auf die Festplatte schreiben,
            # bevor wir die alte Datei ersetzen.
            outfile.flush()
            os.fsync(outfile.fileno())
    except TypeError as error:
        temporary.unlink(missing_ok=True)
        raise ValueError(
            f"Daten können nicht als JSON gespeichert werden: {error}"
        ) from error
    except OSError as error:
        temporary.unlink(missing_ok=True)
        raise OSError(f"Schreiben fehlgeschlagen: {error}") from error
    return temporary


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
