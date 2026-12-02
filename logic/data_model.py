# Gemeinsame Datenstrukturen des Studyplanners.


def empty_data():
    # Erstellt einen neuen, unabhängigen Datenbestand.
    return {
        "schema_version": 1,
        "next_task_id": 1,
        "subjects": [],
        "tasks": [],
        "availability": [],
    }


def task_record(task_id, title, subject, deadline, minutes, priority):
    # Erstellt das Dictionary einer neuen offenen Aufgabe.
    return {
        "id": task_id,
        "title": title,
        "subject": subject,
        "deadline": deadline,
        "estimated_minutes": minutes,
        "priority": priority,
        "completed": False,
    }
