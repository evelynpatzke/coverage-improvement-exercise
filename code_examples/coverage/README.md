# Code Coverage: Beispiele aus der Vorlesung

Hier liegen alle Beispiele aus den Folien „03 Code Coverage: C0 und C1 berechnen“. Dateinamen und Zeilennummern
stimmen mit den Folien überein. Jede Zahl auf den Folien können Sie hier mit einem echten Lauf nachrechnen.

| Datei | Folie | Zeigt |
| ----- | ----- | ----- |
| `classify.py`, `test_classify.py` | 8–11, 17–18, 36–39 | Kontrollflussgraph, Signatur beim Import, Klassen und Grenzwerte |
| `grenzen.py`, `test_grenzen.py` | 11 | Teilbedingungen und Zustand: Was der Graph nicht sieht |
| `was_zaehlt.py`, `test_was_zaehlt.py` | 15, 16, 19 | Was als Statement zählt: Kommentare, Docstrings, `def`, Mehrzeiler |
| `gruss.py` | 20–21 | Mini-Übung: Statements zählen (ohne Test) |
| `grade.py`, `test_grade.py` | 22, 25, 32 | C0 = 83 %, C1 = 75 %, im Bericht „Cover“ 80 % |
| `c0_vs_c1.py`, `test_c0_vs_c1.py` | 26, 29 | `verarbeite()`: 100 % C0, aber nur 50 % C1 |
| `rabatt.py`, `test_rabatt.py` | 27–28 | Mini-Übung: C0 und C1 von Hand berechnen |
| `teile.py`, `test_teile.py` | 35 | 100 % Coverage, und der Bug bleibt |

## Die zwei Befehle von Folie 31

Alle Befehle laufen in diesem Ordner. `uv run` findet das Projekt im Ordner darüber und installiert beim ersten
Mal Python, pytest und pytest-cov.

```bash
cd code_examples/coverage
uv run pytest --cov=. --cov-report=term-missing
uv run pytest --cov=. --cov-branch --cov-report=term-missing
```

Der zweite Befehl misst C0 und C1 und gibt diesen Bericht aus (Python 3.14, coverage.py 7.18):

```text
Name                 Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------------------
c0_vs_c1.py              4      0      2      1    83%   5->7
classify.py              6      0      4      0   100%
grade.py                 6      1      4      1    80%   8
grenzen.py               7      0      2      0   100%
gruss.py                 3      3      0      0     0%   3-6
rabatt.py                6      2      4      2    60%   3, 6
teile.py                 2      0      0      0   100%
test_c0_vs_c1.py         3      0      0      0   100%
test_classify.py        12      0      0      0   100%
test_grade.py            5      0      0      0   100%
test_grenzen.py          6      0      0      0   100%
test_rabatt.py           3      0      0      0   100%
test_teile.py            3      0      0      0   100%
test_was_zaehlt.py       5      0      0      0   100%
was_zaehlt.py           16      2      0      0    88%   44-45
----------------------------------------------------------------
TOTAL                   87      8     16      4    88%
```

`--cov=.` misst auch die Testdateien mit (Tipp auf Folie 31). `gruss.py` importiert kein Test. Darum läuft dort
nicht einmal die `def`-Zeile, aber die Spalte `Stmts` beantwortet die Mini-Übung von Folie 20.

**HTML-Bericht:** Jeder Lauf mit `--cov` schreibt zusätzlich `htmlcov/index.html` in diesen Ordner (eingestellt in
`pyproject.toml`). Öffnen Sie die Datei im Browser und klicken Sie auf ein Beispiel: Nie ausgeführte Zeilen sind rot,
nur teilweise abgedeckte Entscheidungen gelb. Ein Klick auf die Schaltfläche „run“ oben (oder die Taste r) färbt auch
die ausgeführten Zeilen grün. Zeilen ohne Statement bleiben immer ungefärbt, in `was_zaehlt.py` etwa die Docstrings
und Kommentare (Folien 15 und 16).

## Einzelne Folien nachrechnen

**Folie 18: Signatur ohne Aufruf.** `--collect-only` importiert die Tests, führt aber keinen aus. `classify.py`
wird also geladen, `classify()` nie aufgerufen: 1 von 6 Statements, 17 %.

```bash
uv run pytest test_classify.py --collect-only -q --cov=classify --cov-report=term-missing
```

**Folie 36: drei Testsätze.** Jeder Test in `test_classify.py` ist eine Zeile der Tabelle. Mit `-k` läuft nur einer:

```bash
uv run pytest test_classify.py -k zwei_klassen --cov=classify --cov-branch --cov-report=term-missing
uv run pytest test_classify.py -k drei_klassen --cov=classify --cov-branch --cov-report=term-missing
uv run pytest test_classify.py -k grenzwerte --cov=classify --cov-branch --cov-report=term-missing
```

`zwei_klassen` ergibt C0 = 5/6 und C1 = 3/4, im Bericht `6  1  4  1  80%  6`. Die beiden anderen erreichen 100 %.

**Welche Zeilen zählen als Statement? (Folien 15 bis 21)** Nach einem Lauf listet dieser Befehl die Zeilennummern
aller Statements in `was_zaehlt.py` auf. Für `gruss.py` ersetzen Sie den Dateinamen.

```bash
uv run python -c "import coverage; c = coverage.Coverage(); c.load(); print(c.analysis2('was_zaehlt.py')[1])"
```

Die Ausgabe `[7, 14, 17, 18, 21, 22, 28, 29, 32, 35, 37, 39, 42, 44, 45, 48]` sind die 16 Statements von Folie 19.
Docstrings, Kommentare und Fortsetzungszeilen fehlen in der Liste. Der Decorator `@deko` in Zeile 21 zählt als
eigenes Statement.

## Selbst ausprobieren

Ändern Sie den Code und messen Sie neu. Danach setzt `git restore .` alles zurück.

- **Folie 28:** Ergänzen Sie in `test_rabatt.py` die Tests `rabatt(0, True)` und `rabatt(100, False)`. Dann
  erreicht `rabatt.py` 100 % C0 und C1.
- **Folien 11 und 36: verschobene Grenze.** Ändern Sie in `classify.py` `x > 0` zu `x > 1`. `zwei_klassen` und
  `drei_klassen` bleiben grün, mit voller Coverage. Nur `grenzwerte` schlägt fehl, weil `classify(1)` jetzt
  `"zero"` liefert.
- **Folie 38: Code ohne Anforderung.** Fügen Sie direkt unter `def classify(x):` den Sonderfall
  `if x == 13: return "neg"` ein (zwei Zeilen). Alle drei Tests bleiben grün, aber C0 sinkt auf 7/8: Der Bericht
  zeigt die neue Zeile 3 als fehlend.
- **Folie 11: Ausnahmen und Zustand.** Starten Sie in diesem Ordner `uv run python` und geben Sie ein:

  ```python
  from classify import classify
  classify(None)
  from grenzen import merke
  merke(1)
  merke(2)
  ```

  `classify(None)` bricht in Zeile 2 mit `TypeError` ab, diese Kante kennt der Graph nicht. `merke(2)` liefert
  `[1, 2]`, obwohl `test_merke` 100 % Coverage bringt.
