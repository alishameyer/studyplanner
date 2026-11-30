"""
Lesen und Schreiben: reiner Dateizugriff auf JSON-Dateien.

Hier wird nur geöffnet, gelesen und geschrieben (S08: with open(...)).
Ob die Daten inhaltlich stimmen, prüft dieses Modul nicht; das macht
persistence/storage.py mit logic/validation.py.
Fehler werden als ValueError (Inhalt kein JSON) oder OSError
(Datei-/Ordnerproblem) mit verständlicher Meldung weitergegeben.
"""

import json
import os
import tempfile
from pathlib import Path

from config import FILE_ENCODING
from logic.validation import reject_duplicate_keys


def read_json(path):
    """
    Liest eine JSON-Datei und gibt ihren Inhalt zurück.
    FileNotFoundError wird bewusst nicht abgefangen: Was bei einer
    fehlenden Datei passiert, entscheidet storage.load_data.
    """
    try:
        with open(path, "r", encoding=FILE_ENCODING) as infile:
            return json.load(infile, object_pairs_hook=reject_duplicate_keys)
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


def write_temporary_file(path, data):
    """
    Schreibt die Daten als JSON in eine temporäre Datei neben der
    Zieldatei und gibt deren Pfad zurück. Bei einem Fehler wird die
    temporäre Datei wieder gelöscht.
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
            # bevor storage.py die alte Datei ersetzt.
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
