# 📓 STUDYPLANNER

Konsolenanwendung für das Modul **Grundlagen Programmierung** im BSc Wirtschaftsinformatik der FHNW.

> Projektstatus: In Entwicklung. Die beschriebenen Funktionen sind Projektziele.

## Start

Python 3.10 oder neuer, keine externen Python-Pakete:

```bash
python3 main.py
```

Aus dem Projektordner starten. Unter Windows kann `py main.py` verwendet werden. Die Standarddaten liegen in `data/studyplanner_data.json`. Der Ordner ist enthalten.

Optionale Testdaten starten:

```bash
python3 main.py --demo --data data/demo.json
```

Eine vorhandene Demodatei wird nicht überschrieben. Später ohne `--demo` mit `python3 main.py --data data/demo.json` öffnen. Die Demo ist eine Startoption für Prüfungen, keine zusätzliche fachliche Funktion.

## 📝 Analyse

### Problem

Studierende haben Lernaufgaben aus mehreren Fächern mit unterschiedlichen Fristen. Ohne gemeinsame Übersicht ist schwer erkennbar, welche Aufgaben anstehen und ob die verfügbare Lernzeit bis zur jeweiligen Frist ausreicht.

### Anwendungsszenario

Eine studierende Person erfasst Fächer, Lernaufgaben und verfügbare Lernminuten in der Konsole. Der Studyplanner zeigt Aufgaben und Fortschritt an. Reicht die Zeit bis zur Frist nicht aus, zeigt er die fehlenden Minuten an. Die Daten bleiben nach einem Neustart erhalten.

### User Stories und Acceptance Criteria

![User-Stories-Diagramm](https://github.com/user-attachments/assets/09237b59-6b9f-47f0-80a0-d824693cc0c5)

#### Fächer und Aufgaben

**US01 – Fach erfassen: Alisha**

Als studierende Person möchte ich Fächer erfassen, damit ich Aufgaben einem Fach zuordnen kann.

- Fachnamen dürfen nicht leer sein.
- Bereits vorhandene Fachnamen werden nicht doppelt angelegt.
- Ein erfasstes Fach steht bei der Aufgabenerfassung zur Auswahl.

**US02 – Aufgabe erfassen: Laura**

Als studierende Person möchte ich Lernaufgaben erfassen, damit ich weiss, was ich bis wann erledigen muss.

- Eine Aufgabe enthält Titel, vorhandenes Fach, gültige Frist, positive ganze Minutenzahl und Priorität von 1 bis 3.
- Jede Aufgabe erhält eine eindeutige ID und den Status „offen“.
- Ungültige Eingaben werden verständlich gemeldet und nicht gespeichert.

**US03 – Aufgabe bearbeiten: Laura**

Als studierende Person möchte ich Aufgaben bearbeiten, damit ich Änderungen an Inhalt, Frist oder Aufwand berücksichtigen kann.

- Eine Aufgabe kann über ihre ID ausgewählt und bearbeitet werden.
- Geänderte Angaben werden wie bei der Erfassung geprüft.
- Die ID und der Status bleiben erhalten; unbekannte IDs verändern nichts.

**US04 – Aufgaben anzeigen: Xhavid**

Als studierende Person möchte ich meine Aufgaben nach Frist anzeigen, damit ich erkenne, welche Aufgaben als Nächstes anstehen.

- Offene Aufgaben werden nach aufsteigender Frist angezeigt.
- Die Übersicht enthält ID, Titel, Fach, Frist, Aufwand und Priorität; erledigte Aufgaben werden getrennt angezeigt.
- Ohne Aufgaben erscheint eine verständliche Meldung.

**US05 – Aufgabe erledigen: Laura**

Als studierende Person möchte ich Aufgaben als erledigt markieren, damit abgeschlossene Aufgaben nicht erneut eingeplant werden.

- Eine vorhandene offene Aufgabe kann über ihre ID erledigt werden.
- Die Änderung wird bestätigt und ist in der Übersicht sichtbar.
- Bei der nächsten Planberechnung wird die Aufgabe ausgeschlossen.

**US06 – Fortschritt anzeigen: Valentin**

Als studierende Person möchte ich meinen Fortschritt sehen, damit ich erkenne, wie viele Aufgaben abgeschlossen sind.

- Die Anzahl aller, offenen und erledigten Aufgaben wird angezeigt.
- Der Prozentanteil erledigter Aufgaben wird korrekt berechnet.
- Ohne Aufgaben werden 0 Aufgaben und 0 % angezeigt.

**US07 – Lernzeit erfassen: Alisha**

Als studierende Person möchte ich verfügbare Lernminuten pro Tag erfassen, damit der Plan meine tatsächliche Zeit berücksichtigt.

- Ein gültiges Datum und eine positive ganze Minutenzahl werden akzeptiert.
- Eine neue Eingabe für denselben Tag ersetzt den bisherigen Wert.
- Ungültige Angaben werden verständlich gemeldet und nicht übernommen.

**US08 – Lernzeiten anzeigen: Alisha**

Als studierende Person möchte ich meine Lernzeiten anzeigen, damit ich die erfasste Verfügbarkeit überprüfen kann.

- Die Einträge werden chronologisch mit Datum und Minuten angezeigt.
- Die Summe der angezeigten Minuten wird ausgegeben.
- Ohne Einträge erscheint eine verständliche Meldung.

**US09 – Aufgaben nach Fach filtern: Xhavid**

Als studierende Person möchte ich Aufgaben eines bestimmten Fachs anzeigen, damit ich mich gezielt auf ein Fach konzentrieren kann.

- Vorhandene Fächer werden nummeriert zur Auswahl angezeigt.
- Es werden nur die Aufgaben des gewählten Fachs nach aufsteigender Frist angezeigt; offene und erledigte getrennt.
- Hat das Fach keine Aufgaben, erscheint eine verständliche Meldung.

**US10 – Zeitmangel erkennen: Xhavid**

Als studierende Person möchte ich Engpässe erkennen, damit ich bei fehlender Lernzeit rechtzeitig reagieren kann.

- Für nicht vollständig eingeplante Aufgaben werden Titel, Frist und fehlende Minuten angezeigt.
- Fehlende Minuten entsprechen dem Aufwand abzüglich eingeplanter Minuten.
- Überfällige offene Aufgaben werden gekennzeichnet; vollständig eingeplante Aufgaben erhalten keine Engpasswarnung.

**US11 – Daten speichern: Valentin**

Als studierende Person möchte ich meine Eingaben speichern, damit meine Arbeit beim Beenden erhalten bleibt.

- Erfolgreiche Änderungen an Fächern, Aufgaben und Lernzeiten werden automatisch in einer JSON-Datei gespeichert.
- Aufgabenstatus und Umlaute bleiben erhalten.
- Schreibfehler werden gemeldet; das Programm meldet keinen falschen Erfolg.

**US12 – Daten laden: Valentin**

Als studierende Person möchte ich gespeicherte Daten beim Start laden, damit ich mit meinen bisherigen Eingaben weiterarbeiten kann.

- Gespeicherte Daten werden inklusive Aufgaben-IDs und Status geladen; neue Aufgaben erhalten weiterhin eindeutige IDs.
- Fehlt die Datei beim ersten Start, beginnt das Programm mit leeren Daten.
- Beschädigte oder ungültig aufgebaute Dateien werden verständlich gemeldet und nicht automatisch überschrieben.

### Use Cases

| **ID** | **Use Case**                 | **User Story** |
| ---    | ---                          | ---            |
| UC01   | Fach erfassen                | US01           |
| UC02   | Aufgabe erfassen             | US02           |
| UC03   | Aufgabe bearbeiten           | US03           |
| UC04   | Aufgaben anzeigen            | US04           |
| UC05   | Aufgabe erledigen            | US05           |
| UC06   | Fortschritt anzeigen         | US06           |
| UC07   | Lernzeit erfassen            | US07           |
| UC08   | Lernzeiten anzeigen          | US08           |
| UC09   | Aufgaben nach Fach filtern   | US09           |
| UC10   | Zeitmangel erkennen          | US10           |
| UC11   | Daten speichern              | US11           |
| UC12   | Daten laden                  | US12           |

### Beispiel für die Abnahme

Die Engpassprüfung erfolgt am Montag. Eine Aufgabe benötigt **120 Minuten** bis Mittwoch. Montag sind **60 Minute**, Dienstag **30 Minuten** und Donnerstag **90 Minuten** verfügbar.

Bis einschliesslich Mittwoch stehen 90 Minuten zur Verfügung. Das Programm zeigt für diese Aufgabe **30 fehlende Minuten** an. Die Zeit am Donnerstag wird nicht berücksichtigt, weil sie nach der Frist liegt. Ein Lernplan wird nicht erstellt.

## 👥 Team und Aufgabenverteilung

| **Person** | **Uster Stories** | **Konkrete Aufgaben**                                        |
| ---------- | ----------------- | ------------------------------------------------------------ |
| Alisha     | US01, US07, US08  | Fächer erfassen; Lernzeiten erfassen und anzeigen            |
| Laura      | US02, US03, US05  | Aufgaben erfassen, bearbeiten und als erledigt markieren     |
| Xhavid     | US04, US09, US10  | Aufgabenübersicht; Fachfilter und Engpasswarnungen           |
| Valentin   | US06, US11, US12  | Fortschrittsübersicht; Daten speichern und laden             |

Die Tabelle hält unsere Verantwortlichkeiten fest. Sie wird vor der Abgabe mit den tatsächlichen Beiträen abgeglichen. Jede Person übernimmt drei User Stories und muss ihren Code erklären können.

## ⚙️ Umsetzung

### Bedienung

| **Auswahl** | **Funktion**                    |
| ----------- | ------------------------------- |
| 1           | Fach erfassen                   |
| 2           | Aufgabe erfassen                |
| 3           | Aufgabe bearbeiten              |
| 4           | Aufgaben anzeigen               |
| 5           | Aufgabe erledigen               |         
| 6           | Fortschritt anzeigen            |
| 7           | Lernzeit erfassen               |
| 8           | Lernzeiten anzeigen             |
| 9           | Aufgaben nach Fach filtern      |
| 10          | Zeitmangel erkennen             |
| 0           | Beenden                         |

Speichern und Laden erfolgen automatisch. Beim Bearbeiten und Erledigen wählen wir Aufgaben anhand ihrer ID. Die IDs stehen in der Aufgabenübersicht unter Menüpunkt 4. Eine Fachnummer bezeichnet dagegen die Auswahl eines Fachs und ist keine Aufgaben-ID.

### Datumsangaben und Lernzeiten

- Wir erfassen Daten im Format `YYYY-MM-DD`, beispielsweise `2026-12-06`.
- Die Anzeige enthält Datum und deutschen Wochentag, beispielsweise `06.12.2026 (Sonntag)`.
- Pro Datum speichern wir eine positive ganze Anzahl verfügbarer Lernminuten.
- Eine erneute Eingabe für denselben Tag ersetzt den bisherigen Wert.
- Die Übersicht zeigt alle erfassten Einträge chronologisch und ihre Gesamtsumme.
- Auch vergangene Datumswerte können gespeichert und angezeigt werden. Für die Engpassprüfung berücksichtigen wir nur Zeit ab dem heutigen Tag.

### Aufgaben und Fortschritt

Eine Aufgabe wird als Dictionary gespeichert. Mehrere Aufgaben liegen in einer Liste.

| **Feld**              | **Bedeutung**                                         |
| --------------------- | ----------------------------------------------------- |
| `id`                  | Eindeutige, automatisch vergebene Aufgaben-ID         |
| `title`               | Nicht leerer Aufgabentitel                            |
| `subject`             | Vorhandenes Fach                                      |
| `deadline`            | Gültige Frist im Format `YYYY-MM-DD`                  |
| `estimated_minutes`   | Geschätzter Aufwand als positive ganze Minutenzahl    |
| `priority`            | 1 = niedrig, 2 = mittel, 3 = hoch                     |
| `completed`           | `False` für offen, `True` für erledigt                |

Beim Bearbeiten bleiben ID und Status erhalten. Eine leere Eingabe behält den bisherigen Feldwert. Unbekannte IDs verändern keine Aufgabe. Der ID-Zähler wird gespeichert, damit Aufgaben auch nach einem Neustart eindeutige IDs erhalten.

Den Fortschritt berechnen wir anhand der Anzahl erledigter Aufgaben:

`Fortschritt in Prozent = erledigte Aufgaben / alle Aufgaben × 100`

Zwei erledigte von fünf Aufgaben ergeben 40 %. Ohne Aufgaben zeigen wir 0 Aufgaben und 0 % an. Tatsächlich geleistete Lernminuten und prozentualer Teilfortschritt einzelner Aufgaben werden nicht erfasst.

### Zeitmangel erkennen

Wir prüfen offene Aufgaben nach Frist, bei gleicher Frist nach höherer Priorität und danach nach kleinerer ID. Für jede Aufgabe berücksichtigen wir intern noch verfügbare Minuten von heute bis einschliesslich ihrer Frist. Bereits für eine andere Aufgabe berücksichtigte Minuten werden nicht ein zweites Mal gezählt.

Das Ergebnis besteht ausschliesslich aus Engpasswarnungen mit Aufgabentitel, Frist und fehlenden Minuten. Überfällige offene Aufgaben werden gekennzeichnet. Erledigte Aufgaben werden ausgeschlossen. Die Prüfung verändert weder gespeicherte Aufgabenaufwände noch Lernzeiten und erzeugt keine Lernblöcke oder Tagespläne.

### Speicherung

Wir speichern den Datenbestand als UTF-8-JSON in `data/studyplanner_data.json`.

| **Bereich**       | ****Inhalt**                              |
| ----------------- | ----------------------------------------- |
| `schema_version`  | Version des Dateiformats                  |
| `next_task_id`    | Nächste zu vergebende Aufgaben-ID         |
| `subjects`        | Liste der Fachnamen                       |
| `tasks`           | Liste der Aufgaben-Dictionaries           |
| `availability`    | Liste mit Datum und verfügbaren Minuten   |

Die Datei wird beim Start geladen und nach erfolgreichen Änderungen gespeichert. Fehlt sie beim ersten Start, beginnen wir mit leeren Daten. Bei beschädigten oder ungültig aufgebauten Daten wird der Start abgebrochen (die Datei wird nicht überschrieben).

Änderungen werden zunächst auf einer Kopie bearbeitet. Erst nach erfolgreicher Speicherung übernimmt das Programm den neuen Stand. Schreibfehler werden verständlich gemeldet. Umlaute bleiben erhalten.

### Zusammenarbeit

Wir vereinbaren Datenfelder und Funktionsschnittstellen gemeinsam. Jede Person kann ihren Bereich mit Beispieldaten unabhängig entwickeln und prüfen. Änderungen an gemeinsam genutzten Dateien werden abgesprochen und schrittweise integriert. Regelmässige Commits und Pull Requests machen unsere tatsächlichen Beiträge nachvollziehbar.

## ✅ Projektanforderungen

### 1. Interaktive Anwendung – Konsoleneingabe

Wir bedienen die Anwendung über das Menü in `user_interface/cli.py`. Fachnamen, Aufgabenangaben, Aufgaben-IDs und Lernzeiten werden über `input()` eingegeben. Die Steuerung in `app/controller.py` ruft die passenden Funktionen auf und zeigt nach einer Aktion wieder das Menü an.

### 2. Datenvalidierung

Wir prüfen Menüauswahlen, nicht leere Fachnamen und Titel, vorhandene Fächer, gültige Datumswerte, positive ganze Minuten, Prioritäten von 1 bis 3 und Aufgaben-IDs. Fachnamen werden ohne Beachtung von Gross-/Kleinschreibung auf Duplikate geprüft.

Ungültige Eingaben erzeugen eine verständliche Meldung und führen zurück ins Menü. Eine ungültige Aktion verändert keine gespeicherten Daten. Auch beim Laden prüfen wir Datentypen, eindeutige IDs und gültige Fachverweise.

### 3. Dateiverarbeitung – Lesen und Schreiben

`persistence/file_io.py` liest und schreibt die JSON-Datei, `persistence/storage.py` steuert das Laden und Speichern des gesamten Datenbestands. Vor dem Ersetzen der bisherigen Datei wird zunächst eine temporäre Datei im selben Ordner geschrieben. So bleibt bei einem Schreibfehler vor dem Dateiersatz der alte Dateistand erhalten. Eine beschädigte Datei wird nicht stillschweigend durch leere Daten ersetzt. Typische Dateifehler (ungültiges JSON, fehlende Leserechte, Ordner statt Datei, Schreib- oder Ersetzungsfehler) werden mit `try`/`except`/`else`/`finally` abgefangen und als verständliche Meldung weitergegeben. Die Prüfregeln selbst liegen in `logic/validation.py`.

## 🐍 Technische Angaben

- Programmiersprache: Python 3.10 oder neuer.
- Entwicklungsumgebung: GitHub Codespaces beziehungsweise VS Code.
- Anwendungstyp: Kommandozeilenanwendung (CLI).
- Datenstrukturen: Listen und Dictionaries; Mengen zur Duplikatprüfung; Tupel für die feste Reihenfolge der Wochentage.
- Keine externen Python-Pakete oder Datenbank erforderlich.

### Projektstruktur

```
studyplanner/
├── main.py                    # Zentraler Startpunkt
├── config.py                  # Konstanten (Menü, Prioritäten, Dateipfad)
├── app/
│   ├── __init__.py
│   └── controller.py          # Menüschleife, Laden und Speicherzeitpunkt
├── logic/
│   ├── __init__.py
│   ├── tasks.py               # Fächer und Aufgaben
│   ├── availability.py        # Lernzeiten
│   ├── capacity.py            # Engpassprüfung
│   ├── progress.py            # Fortschritt
│   └── validation.py          # Alle Prüfregeln (Eingaben und JSON-Datei)
├── user_interface/
│   ├── __init__.py
│   ├── cli.py                 # Konsoleneingaben
│   └── display.py             # Konsolenausgaben
├── persistence/
│   ├── __init__.py
│   ├── file_io.py             # Lesen und Schreiben der JSON-Datei
│   └── storage.py             # Laden und sicheres Speichern
├── data/                      # Lokale Daten
├── examples/                  # Beispieldaten und Demo-Generator
├── tests/                     # Automatisierte Prüfungen
├── docs/                      # Weitere Dokumentation
├── .devcontainer/             # Codespaces-Konfiguration
└── README.md
```

Der Hauptordner kann im Repository anders heissen. Entscheidend ist, dass wir dort starten, wo `main.py` liegt. Python-Packages enthalten `__init__.py`; reine Dokumentations- und Datenordner benötigen diese Datei nicht.

### Eingabe – Verarbeitung – Ausgabe

| **Schritt**       | **Zuständigkeit**                             |
| ----------------- | --------------------------------------------- |
| Eingabe           | `user_interface/cli.py`                       |
| Verarbeitung      | Module in `logic/`                            |
| Ausgabe           | `user_interface/display.py`                   |
| Lesen/Schreiben   | `persistence/file_io.py`                      |
| Speichern/Laden   | `persistence/storage.py`                      |
| Ablaufsteuerung   | `app/controller.py`, gestartet über `main.py` |
| Konstanten        | `config.py`                                   |

Berechnungsfunktionen bekommen Parameter und geben Ergebnisse mit `return` zurück. Konsoleneingaben, Berechnung und Ausgabe bleiben getrennt. Es werden keine manuellen Änderungen an `sys.path` vorgenommen.

### Verwendete Bibliotheken

| **Bibliothek**                    | **Verwendung**                                            |
| --------------------------------- | --------------------------------------------------------- |
| `datetime`                        | Datumsprüfung, Fristen und Wochentage                     |
| `json`                            | JSON lesen und schreiben                                  |
| `pathlib`                         | Plattformunabhängige Dateipfade                           |
| `copy`                            | Unabhängige Kopie verschachtelter Daten vor Änderungen    |
| `tempfile`, `os`                  | Temporäres Schreiben und Ersetzen der Datendatei          |
| `argparse`                        | Startoptionen für einen Datenpfad und Beispieldaten       |
| `unittest`, `unittest.mock`       | Automatisierte Tests und simulierte Fehlerfälle           |
| `io`, `contextlib`, `subprocess`  | Konsolenausgaben und Programmneustarts in Tests prüfen    |

Diese Bibliotheken gehören zur Python-Standardbibliothek. Erweiterte Test- und Dateitechniken sind in `docs/UNTERRICHTSBEZUG.md` erläutert.

## ▶️ Start und Bedienung

1. Das Repository in Codespaces oder lokal in VS Code öffnen.
2. Ein Terminal im Projektordner mit `main.py` öffnen.
3. In Codespaces starten:

   ```bash
   python3 main.py
   ```

4. Zuerst über Menüpunkt 1 ein Fach erfassen, danach über Menüpunkt 2 eine Aufgabe.
5. Über Menüpunkt 4 die Aufgaben-IDs nachsehen. Diese werden zum Bearbeiten und Erledigen verwendet.
6. Lernzeiten über Menüpunkt 7 erfassen und Engpässe über Menüpunkt 10 prüfen.
7. Mit Menüpunkt 0 beenden. Erfolgreiche Änderungen sind bereits gespeichert.

Unter Windows kann abhängig von der Python-Installation `py main.py` oder `python main.py` verwendet werden.

### Mit Beispieldaten ausprobieren

```bash
python3 main.py --demo --data data/demo.json
```

Die Demo legt einmalig eine neue Datei mit Beispielaufgaben an. Eine vorhandene Datei wird nicht überschrieben. Anschliessend öffnen wir sie ohne `--demo`:

```bash
python3 main.py --data data/demo.json
```

Der normale Start ohne Argumente verwendet weiterhin `data/studyplanner_data.json`. Demo- und Standarddaten sind getrennt.

## 🧪 Tests

Einfache Funktionsprüfungen mit Assertions:

```bash
python3 -m tests.course_checks
```

Vollständige automatisierte Testsuite:

```bash
python3 -m unittest discover -s tests -v
```

Die Prüfungen decken Normalfälle, Randfälle und ungültige Angaben ab. Dazu gehören doppelte Fachnamen, falsche Feldwerte, unbekannte IDs, leere Übersichten, Zeitmangel vor Fristen, gemeinsam benötigte Lernzeit, Speichern und Neustart sowie beschädigte Dateien und Schreibfehler.

Die zuletzt bereitgestellte Referenzfassung besteht 34 Tests und vier einfache assert-Prüfbeispiele. Nach Änderungen an unserem eigenen Projekt führen wir die Prüfungen erneut aus; das Ergebnis der Referenz ist kein automatischer Nachweis für einen veränderten Teamstand.

## 📚 Quellen und Hilfsmittel

- [PizzaRP-Referenzprojekt](https://github.com/Python-Foundations-Programming/PizzaRP-Pizzeria-Reference-Project): Ausgangspunkt für die Dokumentationsstruktur und die drei Pflichtanforderungen.
- Unterrichtsfolien Grundlagen Programmierung, insbesondere IPO, Module und Packages, Kontrollstrukturen, Datenstrukturen sowie Funktionen, Tests und Debugging.
- Projektrichtlinien HS26, Bewertungsraster, Designempfehlungen und PEP-8-Kurzleitfaden des Moduls.
- ChatGPT: Unterstützung bei Planung und Dokumentationsentwürfen

## Abgabe

Gemäss den vorliegenden HS26-Projektrichtlinien ist die Abgabe am **6. Dezember 2026 um 23:55 Uhr** fällig. Einzureichen ist das PDF unserer tatsächlichen Schlusspräsentation mit einem Link zum öffentlichen GitHub-Repository.

Alle vier Teammitglieder nehmen an der Präsentation und Fragerunde teil und können ihre Umsetzung erklären. Tatsächliche Beiträge, Testergebnisse und verwendete Hilfsmittel werden vor der Abgabe abschliessend überprüft.