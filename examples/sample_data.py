"""
Erstellt Beispieldaten relativ zu heute für eine reproduzierbare Demo.
"""

from datetime import date, timedelta

from logic.availability import set_availability
from persistence.storage import empty_data
from logic.tasks import add_subject, create_task, complete_task


def demo_data(today=None):
    """120 Minuten bis Tag +2; davor nur 90 frei; später 90 frei."""
    today = date.today() if today is None else today
    data = empty_data()
    add_subject(data, "Programmieren")
    add_subject(data, "Mathematik")
    deadline = (today + timedelta(days=2)).isoformat()
    create_task(data, "Python üben", "Programmieren", deadline, 120, 3)
    done = create_task(data, "Mathe-Quiz", "Mathematik", deadline, 20, 1)
    complete_task(data, done)
    create_task(
        data, "Alte Übung", "Mathematik",
        (today - timedelta(days=1)).isoformat(), 15, 2,
    )
    for offset, minutes in ((0, 60), (1, 30), (3, 90)):
        set_availability(
            data, (today + timedelta(days=offset)).isoformat(), minutes
        )
    return data
