# Daten als JSON lesen und schreiben.

import json

from logic.validation import validate_data


def load_data(file_path):
    # Liest und prüft die gespeicherten Daten.
    with open(file_path, "r", encoding="utf-8") as stream:
        data = json.load(stream)

    validate_data(data)

    return data


def save_data(file_path, data):
    # Prüft die Daten vor dem Schreiben.
    validate_data(data)

    with open(file_path, "w", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)
