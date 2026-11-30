"""
US12: Datenbestand aus der JSON-Datei lesen (Eingabe).

Dieses Modul öffnet die Datendatei nur zum Lesen. Die Prüfregeln liegen
in logic/validation.py. Fehler werden als ValueError (Inhalt ungültig)
oder OSError (Datei-/Ordnerproblem) mit verständlicher Meldung
weitergegeben; ausgeben (print) macht der Controller.
"""

import json
from pathlib import Path

from config import FILE_ENCODING, LIST_KEYS, SCHEMA_VERSION
from logic.validation import reject_duplicate_keys, validate_data


def empty_data():
    """Liefert bei jedem Aufruf einen neuen, leeren Datenbestand."""
    data = {"schema_version": SCHEMA_VERSION, "next_task_id": 1}
    for key in LIST_KEYS:
        data[key] = []
    return data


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
