# Testprotokoll

Testdatum: 02.12.2026
Durchgeführt von: Alisha Meyer
Testumgebung: GitHub Codespaces

## Manuelle Prüfung

Der vereinbarte Testablauf wurde erfolgreich durchgeführt:
- Leere Übersichten und ungültige Menüauswahl
- Fächer erfassen und doppelte Fachnamen ablehnen
- Aufgaben erfassen, bearbeiten und erledigen
- Ungültige Aufgabenangaben und unbekannte IDs ablehnen
- Aufgabenübersicht und Fachfilter
- Lernzeiten erfassen, ersetzen und chronologisch anzeigen
- Fortschritt berechnen
- Zeitmangel, Fristgrenzen und überfällige Aufgaben erkennen
- Lernminuten nicht mehrfach berücksichtigen
- Daten nach einem Neustart wieder laden
- Unvollständige Eingabe mit Ctrl+C abbrechen
- Automatisches Seeding bei fehlender Datei

## Gefundene und behobene Fehler

- Fortschrittsanzeige: Rückgabeschlüssel completed korrigiert
- Engpassberechnung: Fehlendes return shortfalls ergänzt
- Fachnamenprüfung: Textbereinigung und Rückgabewert korrigiert.

Die betroffenen Funktionen wurden anschliessend erneut geprüft.

## Grenzen

Die einfache Speicherung bietet keinen atomaren Dateiersatz.
cat > docs/testprotokoll.md <<'E0F'
# Testprotokoll

Testdatum: 02.12.2026
Durchgeführt von: Alisha Meyer
Testumgebung: GitHub Codespaces

## Manuelle Prüfung

Der vereinbarte Testablauf wurde erfolgreich durchgeführt:
- Leere Übersichten und ungültige Menüauswahl
- Fächer erfassen und doppelte Fachnamen ablehnen
- Aufgaben erfassen, bearbeiten und erledigen
- Ungültige Aufgabenangaben und unbekannte IDs ablehnen
- Aufgabenübersicht und Fachfilter
- Lernzeiten erfassen, ersetzen und chronologisch anzeigen
- Fortschritt berechnen
- Zeitmangel, Fristgrenzen und überfällige Aufgaben erkennen
- Lernminuten nicht mehrfach berücksichtigen
- Daten nach einem Neustart wieder laden
- Unvollständige Eingabe mit Ctrl+C abbrechen
- Automatisches Seeding bei fehlender Datei

## Gefundene und behobene Fehler

- Fortschrittsanzeige: Rückgabeschlüssel completed korrigiert
- Engpassberechnung: Fehlendes return shortfalls ergänzt
- Fachnamenprüfung: Textbereinigung und Rückgabewert korrigiert.

Die betroffenen Funktionen wurden anschliessend erneut geprüft.
