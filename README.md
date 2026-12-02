# STUDYPLANNER

Konsolenanwendung für das Modul **Grundlagen Programmierung**
im BSc Wirtschaftsinformatik der FHNW.

**Team:** Alisha, Laura, Xhavid und Valentin

## Start

Das Repository in GitHub Codespaces oder lokal in VS Code öffnen.
Das Terminal muss sich im Projektordner befinden, in dem `main.py` liegt.

```bash
python3 main.py
```

Unter Windows kann abhängig von der Installation folgender Befehl
verwendet werden:

```bash
python3 main.py
```

Voraussetzungen:

- Python 3.10 oder neuer
- Keine zusätzlichen Python-Pakete
- Vorhandener Ordner `data`

Die Anwendung verwendet die Datei `data/studyplanner_data.json`.

Fehlt diese Datei, werden automatisch Beispieldaten erzeugt und
gespeichert. Vorhandene gültige Dateien werden geladen und nicht durch
Beispieldaten ersetzt.

## Analyse

### Problem

Studierende haben Lernaufgaben aus mehreren Fächern mit unterschiedlichen
Fristen. Ohne gemeinsame Übersicht ist schwer erkennbar, welche Aufgaben
anstehen und ob die verfügbare Lernzeit bis zur jeweiligen Frist ausreicht.

### Anwendungsszenario

Eine studierende Person erfasst Fächer, Lernaufgaben und verfügbare
Lernminuten in der Konsole. Der Studyplanner zeigt Aufgaben und Fortschritt
an. Reicht die Zeit bis zu einer Frist nicht aus, zeigt er die fehlenden
Minuten an. Die Daten bleiben nach einem Neustart erhalten.

Die Anwendung erstellt keinen Tages- oder Wochenplan.

### User Stories und Acceptance Criteria

#### Fächer und Aufgaben

**US01 – Fach erfassen: Alisha**

Als studierende Person möchte ich Fächer erfassen,
damit ich Aufgaben einem Fach zuordnen kann.

- Fachnamen dürfen nicht leer sein.
- Bereits vorhandene Fachnamen werden unabhängig von der
  Gross- und Kleinschreibung nicht doppelt angelegt.
- Ein erfasstes Fach steht bei der Aufgabenerfassung zur Auswahl.

**US02 – Aufgabe erfassen: Laura**

Als studierende Person möchte ich Lernaufgaben erfassen,
damit ich weiss, was ich bis wann erledigen muss.

- Eine Aufgabe enthält Titel, vorhandenes Fach, gültige Frist,
  positive ganze Minutenzahl und Priorität von 1 bis 3.
- Jede Aufgabe erhält eine eindeutige ID und den Status „offen“.
- Ungültige Eingaben werden verständlich gemeldet und nicht gespeichert.

**US03 – Aufgabe bearbeiten: Laura**

Als studierende Person möchte ich Aufgaben bearbeiten,
damit ich Änderungen an Inhalt, Frist oder Aufwand berücksichtigen kann.

- Eine Aufgabe kann über ihre ID ausgewählt und bearbeitet werden.
- Geänderte Angaben werden wie bei der Erfassung geprüft.
- Die ID und der Status bleiben erhalten; unbekannte IDs verändern nichts.

#### Übersicht und Fortschritt

**US04 – Aufgaben anzeigen: Xhavid**

Als studierende Person möchte ich meine Aufgaben nach Frist anzeigen,
damit ich erkenne, welche Aufgaben als Nächstes anstehen.

- Offene Aufgaben werden nach aufsteigender Frist angezeigt.
- Die Übersicht enthält ID, Titel, Fach, Frist, Aufwand und Priorität;
  erledigte Aufgaben werden getrennt angezeigt.
- Ohne Aufgaben erscheint eine verständliche Meldung.

**US05 – Aufgabe erledigen: Laura**

Als studierende Person möchte ich Aufgaben als erledigt markieren,
damit abgeschlossene Aufgaben nicht mehr als offene Arbeit zählen.

- Eine vorhandene offene Aufgabe kann über ihre ID erledigt werden.
- Die Änderung wird bestätigt und ist in der Übersicht sichtbar.
- Bei der nächsten Engpassprüfung wird die Aufgabe ausgeschlossen.

**US06 – Fortschritt anzeigen: Valentin**

Als studierende Person möchte ich meinen Fortschritt sehen,
damit ich erkenne, wie viele Aufgaben abgeschlossen sind.

- Die Anzahl aller, offenen und erledigten Aufgaben wird angezeigt.
- Der Prozentanteil erledigter Aufgaben wird korrekt berechnet.
- Ohne Aufgaben werden 0 Aufgaben und 0 % angezeigt.

#### Lernzeiten und Fachfilter

**US07 – Lernzeit erfassen: Alisha**

Als studierende Person möchte ich verfügbare Lernminuten pro Tag erfassen,
damit die Engpassprüfung meine tatsächliche Zeit berücksichtigt.

- Ein gültiges Datum und eine positive ganze Minutenzahl werden akzeptiert.
- Eine neue Eingabe für denselben Tag ersetzt den bisherigen Wert.
- Ungültige Angaben werden verständlich gemeldet und nicht übernommen.

**US08 – Lernzeiten anzeigen: Alisha**

Als studierende Person möchte ich meine Lernzeiten anzeigen,
damit ich die erfasste Verfügbarkeit überprüfen kann.

- Die Einträge werden chronologisch mit Datum und Minuten angezeigt.
- Die Summe der angezeigten Minuten wird ausgegeben.
- Ohne Einträge erscheint eine verständliche Meldung.

**US09 – Aufgaben nach Fach filtern: Xhavid**

Als studierende Person möchte ich Aufgaben eines bestimmten Fachs
anzeigen, damit ich mich gezielt auf ein Fach konzentrieren kann.

- Vorhandene Fächer werden nummeriert zur Auswahl angezeigt.
- Nur Aufgaben des gewählten Fachs werden nach aufsteigender Frist
  angezeigt; offene und erledigte Aufgaben werden getrennt.
- Hat das Fach keine Aufgaben, erscheint eine verständliche Meldung.

#### Engpässe und Speicherung

**US10 – Zeitmangel erkennen: Xhavid**

Als studierende Person möchte ich Engpässe erkennen,
damit ich bei fehlender Lernzeit rechtzeitig reagieren kann.

- Bei unzureichender Lernzeit werden Aufgabentitel, Frist und
  fehlende Minuten angezeigt.
- Fehlende Minuten entsprechen dem Aufwand abzüglich der intern
  berücksichtigten Lernminuten bis zur Frist.
- Überfällige offene Aufgaben werden gekennzeichnet; vollständig
  abgedeckte Aufgaben erhalten keine Engpasswarnung.

**US11 – Daten speichern: Valentin**

Als studierende Person möchte ich meine Eingaben speichern,
damit meine Arbeit beim Beenden erhalten bleibt.

- Erfolgreiche Änderungen an Fächern, Aufgaben und Lernzeiten
  werden automatisch in einer JSON-Datei gespeichert.
- Aufgabenstatus und Umlaute bleiben erhalten.
- Schreibfehler werden gemeldet; das Programm meldet keinen falschen Erfolg.

**US12 – Daten laden: Valentin**

Als studierende Person möchte ich gespeicherte Daten beim Start laden,
damit ich mit meinen bisherigen Eingaben weiterarbeiten kann.

- Gespeicherte Daten werden inklusive Aufgaben-IDs und Status geladen;
  neue Aufgaben erhalten weiterhin eindeutige IDs.
- Fehlt die Datei, werden automatisch Beispieldaten erzeugt und gespeichert.
  Vorhandene gültige Dateien mit leeren Listen bleiben leer.
- Beschädigte oder ungültig aufgebaute Dateien werden verständlich
  gemeldet und nicht automatisch überschrieben.

### Use Cases

| ID | Use Case | User Story |
| --- | --- | --- |
| UC01 | Fach erfassen | US01 |
| UC02 | Aufgabe erfassen | US02 |
| UC03 | Aufgabe bearbeiten | US03 |
| UC04 | Aufgaben anzeigen | US04 |
| UC05 | Aufgabe erledigen | US05 |
| UC06 | Fortschritt anzeigen | US06 |
| UC07 | Lernzeit erfassen | US07 |
| UC08 | Lernzeiten anzeigen | US08 |
| UC09 | Aufgaben nach Fach filtern | US09 |
| UC10 | Zeitmangel erkennen | US10 |
| UC11 | Daten speichern | US11 |
| UC12 | Daten laden | US12 |

### Beispiel für die Abnahme

Die Prüfung erfolgt am Montag. Eine einzelne offene Aufgabe benötigt
**120 Minuten** bis Mittwoch.

Verfügbare Lernzeit:

- Montag: 60 Minuten
- Dienstag: 30 Minuten
- Donnerstag: 90 Minuten

Bis einschliesslich Mittwoch stehen 90 Minuten zur Verfügung.
Das Programm zeigt **30 fehlende Minuten** an.

Die Zeit am Donnerstag wird nicht berücksichtigt, weil sie nach der Frist
liegt. Ein Lernplan wird nicht erstellt.

## Team und Aufgabenverteilung

| Person | User Stories | Verantwortungsbereich |
| --- | --- | --- |
| Alisha | US01, US07, US08 | Fächer und Lernzeiten |
| Laura | US02, US03, US05 | Aufgaben erfassen, bearbeiten und erledigen |
| Xhavid | US04, US09, US10 | Aufgabenübersicht, Fachfilter und Engpassprüfung |
| Valentin | US06, US11, US12 | Fortschritt, Speichern und Laden |

Jede Person ist für drei User Stories verantwortlich.
Änderungen an gemeinsam verwendeten Dateien werden im Team abgestimmt.
Die tatsächlichen Beiträge werden über die GitHub-Historie nachvollziehbar.

## Bedienung und Regeln

### Hauptmenü

| Auswahl | Funktion |
| --- | --- |
| 1 | Fach erfassen |
| 2 | Aufgabe erfassen |
| 3 | Aufgabe bearbeiten |
| 4 | Aufgaben anzeigen |
| 5 | Aufgabe erledigen |
| 6 | Fortschritt anzeigen |
| 7 | Lernzeit erfassen |
| 8 | Lernzeiten anzeigen |
| 9 | Aufgaben nach Fach filtern |
| 10 | Zeitmangel erkennen |
| 0 | Beenden |

Speichern und Laden erfolgen automatisch.

### Aufgaben und IDs

Jede Aufgabe erhält eine fortlaufende, eindeutige ID.

Die ID wird beim Bearbeiten und Erledigen verwendet.
Sie steht in der Aufgabenübersicht unter Menüpunkt 4 und bleibt
unabhängig von der angezeigten Reihenfolge erhalten.

Eine Fachnummer bezeichnet dagegen die Auswahl eines Fachs
und ist keine Aufgaben-ID.

Beim Bearbeiten behält eine leere Eingabe den bisherigen Feldwert.
ID und Erledigt-Status bleiben erhalten.

### Datumsangaben und Lernzeiten

- Eingabeformat: `YYYY-MM-DD`, beispielsweise `2026-12-06`.
- Die Anzeige enthält das Datum und den deutschen Wochentag.
- Pro Datum wird eine positive ganze Anzahl Lernminuten gespeichert.
- Eine erneute Eingabe für denselben Tag ersetzt den bisherigen Wert.
- Die Lernzeitenübersicht zeigt alle Einträge und ihre Gesamtsumme.
- Vergangene Daten dürfen gespeichert und angezeigt werden.
- Für die Engpassprüfung zählt nur verfügbare Zeit ab heute.

### Prioritäten

- `1`: niedrig
- `2`: mittel
- `3`: hoch

### Fortschritt

Der Fortschritt bezieht sich auf die Anzahl erledigter Aufgaben:

`Fortschritt = erledigte Aufgaben / alle Aufgaben × 100`

Zwei erledigte von fünf Aufgaben ergeben 40 %.
Ohne Aufgaben beträgt der Fortschritt 0 %.

Bereits geleistete Teilminuten einzelner Aufgaben werden nicht erfasst.

### Zeitmangel erkennen

Offene Aufgaben werden in dieser Reihenfolge berücksichtigt:

1. Frühere Frist
2. Bei gleicher Frist höhere Priorität
3. Danach kleinere Aufgaben-ID

Verfügbare Tage werden chronologisch ab heute bis einschliesslich
der jeweiligen Frist berücksichtigt.

Intern verwendete Minuten werden abgezogen, damit mehrere Aufgaben
dieselbe Zeit nicht doppelt verwenden.

Die Prüfung verändert die gespeicherten Lernzeiten nicht.
Sie erzeugt ausschliesslich Engpasswarnungen, keine Tagespläne.
Erledigte Aufgaben werden ausgeschlossen.

## Daten und Speicherung

### Datenstruktur

Eine einzelne Aufgabe ist ein Dictionary.
Mehrere Aufgaben werden in einer Liste gespeichert.

| Aufgabenfeld | Bedeutung |
| --- | --- |
| `id` | Eindeutige Aufgaben-ID |
| `title` | Nicht leerer Titel |
| `subject` | Vorhandenes Fach |
| `deadline` | Gültige Frist im ISO-Format |
| `estimated_minutes` | Geschätzter Aufwand in Minuten |
| `priority` | Priorität von 1 bis 3 |
| `completed` | Offen oder erledigt |

Die gesamte JSON-Datei enthält:

| Bereich | Inhalt |
| --- | --- |
| `schema_version` | Version des Dateiformats |
| `next_task_id` | Nächste zu vergebende Aufgaben-ID |
| `subjects` | Liste der Fachnamen |
| `tasks` | Liste der Aufgaben |
| `availability` | Liste der verfügbaren Lernminuten pro Datum |

Die Erstellung der gemeinsamen Datenstrukturen ist in
`logic/data_model.py` zusammengeführt.

### Laden und Speichern

Die Datendatei wird beim Start gelesen und geprüft.

Änderungen erfolgen zunächst auf einer unabhängigen Kopie.
Nach erfolgreichem Speichern übernimmt die Anwendung diese Kopie
als aktuellen Datenbestand.

Ungültige Eingaben werden nicht gespeichert.
Eine beschädigte Datei wird beim Laden gemeldet und nicht automatisch
durch leere Daten oder Beispieldaten ersetzt.

### Automatische Beispieldaten

Fehlt `data/studyplanner_data.json`, erzeugt die Anwendung:

- Vier Fächer
- Acht Aufgaben
- Davon zwei erledigte Aufgaben
- Eine überfällige offene Aufgabe
- Lernzeiten für sieben Tage

Fristen und Lernzeiten werden relativ zum aktuellen Datum erzeugt.
Die Beispieldaten entstehen nur beim Anlegen einer fehlenden Datei.
Vorhandene Daten werden nicht bei jedem Start verändert.

Die Erzeugung liegt in `examples/sample_data.py`.

### Grenzen der Speicherung

Die Anwendung schreibt direkt mit `json.dump` in die Datendatei.
Es gibt keinen atomaren Dateiersatz und keine automatische Sicherungsdatei.

Ein Abbruch während des Schreibens kann die Datei beschädigen.
Vor Änderungen an persönlichen Datendateien sollte eine Sicherung
erstellt werden.

Gleichzeitige Zugriffe mehrerer Programminstanzen auf dieselbe Datei
sind nicht abgesichert.

## Projektanforderungen

### Interaktive Anwendung

Die Bedienung erfolgt über Konsoleneingaben mit `input()`.
Ergebnisse und Fehlermeldungen werden mit `print()` ausgegeben.

Das Menü wird nach einer abgeschlossenen Aktion erneut angezeigt.

### Datenvalidierung

Die gemeinsamen Prüfungen liegen in `logic/validation.py`.

Geprüft werden unter anderem:

- Nicht leere Fachnamen und Aufgabentitel
- Doppelte Fachnamen
- Vorhandene Fächer bei Aufgaben
- Gültige Kalenderdaten
- Positive ganze Minuten
- Prioritäten von 1 bis 3
- Vorhandene und eindeutige Aufgaben-IDs
- Struktur und Datentypen gespeicherter Daten

Fehler werden verständlich angezeigt.
Ungültige Bearbeitungsversuche verändern den bisherigen Datenbestand nicht.

### Dateiverarbeitung

`persistence/storage.py` liest und schreibt UTF-8-JSON-Dateien.

Dafür werden `with open`, `json.load` und `json.dump` verwendet.
Die Prüfungen der Daten sind von der Dateiverarbeitung getrennt.

## Technischer Aufbau

### Dateien

| Datei | Aufgabe |
| --- | --- |
| `main.py` | Anwendung starten |
| `app/controller.py` | Ablauf, Menüschleife, Seeding und Fehlerbehandlung |
| `logic/data_model.py` | Gemeinsame Datenstrukturen erstellen |
| `logic/validation.py` | Eingaben und gespeicherte Daten prüfen |
| `logic/tasks.py` | Fächer und Aufgaben verwalten und auswählen |
| `logic/availability.py` | Lernzeiten erfassen und sortieren |
| `logic/capacity.py` | Fehlende Lernminuten berechnen |
| `logic/progress.py` | Aufgabenfortschritt berechnen |
| `user_interface/cli.py` | Menü anzeigen und Eingaben sammeln |
| `user_interface/display.py` | Ergebnisse formatieren und anzeigen |
| `persistence/storage.py` | JSON lesen und schreiben |
| `examples/sample_data.py` | Beispieldaten erzeugen |
| `data/studyplanner_data.json` | Benutzerdaten speichern |
| `tests/course_checks.py` | Automatische Prüfungen mit assert |
| `tests/data/roundtrip.json` | Vom Testlauf erzeugte Testdatei |
| `docs/testprotokoll.md` | Manuelle Testergebnisse dokumentieren |

Die Paketordner enthalten jeweils eine `__init__.py`.
Die Konfiguration unter `.devcontainer` und `.vscode` dient der
Entwicklungsumgebung.

### Eingabe – Verarbeitung – Ausgabe

| Bereich | Zuständigkeit |
| --- | --- |
| Eingabe | `user_interface/cli.py` |
| Verarbeitung | Module in `logic` |
| Ausgabe | `user_interface/display.py` |
| Dateiverarbeitung | `persistence/storage.py` |
| Ablaufsteuerung | `app/controller.py` |

Funktionen übernehmen klar abgegrenzte Aufgaben.
Berechnungen sind von Konsoleneingaben und Dateizugriffen getrennt.

### Verwendete Bibliotheken

| Bibliothek | Verwendung |
| --- | --- |
| `json` | Daten lesen, schreiben und unabhängig kopieren |
| `datetime` | Datum prüfen, Wochentage und relative Termine berechnen |

Beide gehören zur Python-Standardbibliothek.
Es sind keine zusätzlichen Python-Pakete erforderlich.

Die Umsetzung verwendet die Grundlagen der Unterrichtsfolien:
Funktionen, Bedingungen, Schleifen, Listen, Tupel, Dictionaries,
Dateiverarbeitung, Exceptions und Assertions.

Die Datumsbibliothek ist eine bewusst gewählte Ergänzung.
ISO 8601 bezeichnet das verwendete Datumsformat `YYYY-MM-DD`.

## Tests

### Automatische Prüfungen

Im Projektordner ausführen:

```bash
python3 -m tests.course_checks
```

Die Datei verwendet `assert` entsprechend den Unterrichtsbeispielen
aus S07.

Sie enthält neun Prüfgruppen:

1. Fächer erfassen und ungültige Namen ablehnen
2. Aufgaben erstellen, finden und bearbeiten
3. Ungültige Aufgabenangaben ablehnen
4. Sortierung, Fachfilter und Fortschritt prüfen
5. Lernzeiten erfassen, ersetzen und sortieren
6. Fristgrenzen und fehlende Minuten prüfen
7. Gemeinsame Kapazität, Priorität und Überfälligkeit prüfen
8. JSON speichern, laden und ungültige Daten ablehnen
9. Beispieldaten, unabhängige Kopien und Validierung prüfen

Bei erfolgreichem Durchlauf erscheint:

```text
9 Prüfgruppen mit assert erfolgreich.
```

Die Tests erzeugen und überschreiben ausschliesslich
`tests/data/roundtrip.json`. Die normale Datendatei wird nicht verändert.

Nach Codeänderungen müssen die Prüfungen erneut ausgeführt werden.
Bestandene Assertions bestätigen die geprüften Fälle,
garantieren aber keine vollständige Fehlerfreiheit.

### Manuelle Prüfungen

Zusätzlich werden Menübedienung, Ausgaben und vollständige Abläufe geprüft:

- Alle Menüpunkte
- Leere Datenbestände
- Ungültige Eingaben
- Aufgaben bearbeiten und erledigen
- Lernzeiten ersetzen
- Fachfilter und Engpasswarnungen
- Speicherung und Neustart
- Abbruch einer unvollständigen Eingabe
- Automatisches Seeding

Ergebnisse und behobene Fehler stehen im
[Testprotokoll](docs/testprotokoll.md).

## Quellen und Hilfsmittel

- [PizzaRP-Referenzprojekt](https://github.com/Python-Foundations-Programming/PizzaRP-Pizzeria-Reference-Project):
  Ausgangspunkt für die Dokumentationsstruktur.
- Unterrichtsfolien Grundlagen Programmierung S01 bis S09
  sowie die Wiederholungsunterlagen.
- Projektrichtlinien HS26 und Bewertungsraster.
- Designempfehlungen und PEP-8-Kurzleitfaden des Moduls.
- ChatGPT: Unterstützung bei Planung, Erklärungen und Dokumentation.

## Abgabe und Vorstellung

Abgabetermin gemäss den schriftlichen Projektrichtlinien:
**6. Dezember 2026, 23:55 Uhr**.

Repository:
[github.com/alishameyer/studyplanner](https://github.com/alishameyer/studyplanner)

Die Vorstellung behandelt:
- Begründung der Themenwahl
- Projektziele und Funktionen
- Arbeitsverteilung, Highlights und aufgetretene Probleme
- Live-Demo
- Individuelle Fragen zur Umsetzung der User Stories

Alle vier Teammitglieder bereiten sich darauf vor, den Code und
insbesondere ihre eigenen User Stories zu erklären.

Die schriftlichen Richtlinien nennen ein Präsentations-PDF mit
Repository-Link als Abgabe. Eine abweichend vereinbarte Abgabeform
richtet sich nach der Absprache mit dem Dozenten.