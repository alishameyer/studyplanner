"""Startet den Studyplanner (einziger Startpunkt des Programms)."""

from app.controller import main

# Python setzt __name__ auf "__main__", wenn diese Datei direkt gestartet
# wird (python3 main.py). Wird sie nur importiert, z. B. von einem Test,
# läuft main() nicht automatisch los.
# SystemExit gibt den Rückgabewert von main() (0 = ok, 1 = Fehler) an
# das Betriebssystem weiter.
if __name__ == "__main__":
    raise SystemExit(main())
