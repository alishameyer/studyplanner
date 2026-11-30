"""
US11/US12: Datenbestand als JSON lesen und schreiben.

Nur dieses Modul greift auf die Datendatei zu. Die Prüfregeln liegen in
logic/validation.py. Fehler werden als ValueError (Inhalt ungültig) oder
OSError (Datei-/Ordnerproblem) mit verständlicher Meldung weitergegeben;
ausgeben (print) macht der Controller.
"""

import json
import os
import tempfile
from pathlib import Path

from config import FILE_ENCODING, LIST_KEYS, SCHEMA_VERSION
from logic.validation import reject_duplicate_keys, validate_data


def empty_data():
    """Liefert bei jedem Aufruf einen neuen, leeren Datenbestand."""
    data = {"schema_version": SCHEMA_VERSION, "next_task_id": 1}
    for key in LIST_KEYS:
        data[key] = []
    return data


# ---------------------------------------------------------------------------
# Lesen
# ---------------------------------------------------------------------------

def load_data(file_path):
    """
    Liest und prüft die Datendatei.
    Nur eine fehlende Datei ergibt leere Daten (erster Start).
    Jeder andere Fehler wird gemeldet, damit eine beschädigte Datei
    nicht unbemerkt durch leere Daten ersetzt wird.
    """
    path = Path(file_path)
    try:
        with open(path, "r", encoding=FILE_ENCODING) as infile:
            data = json.load(infile, object_pairs_hook=reject_duplicate_keys)
    except FileNotFoundError:
        return empty_data()
    except IsADirectoryError as error:
        raise OSError(f"{path} ist ein Ordner, keine Datei.") from error
    except PermissionError as error:
        raise OSError(f"Keine Leserechte für {path}.") from error
    except UnicodeDecodeError as error:
        raise ValueError(f"{path} ist keine UTF-8-Textdatei.") from error
    except json.JSONDecodeError as error:
        raise ValueError(
            f"{path} enthält kein gültiges JSON "
            f"(Zeile {error.lineno}, Spalte {error.colno})."
        ) from error
    else:
        # Wird nur ausgeführt, wenn das Lesen ohne Exception geklappt hat.
        validate_data(data)
        return data


# ---------------------------------------------------------------------------
# Schreiben
# ---------------------------------------------------------------------------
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
