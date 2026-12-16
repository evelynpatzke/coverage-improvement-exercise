# Coverage-Übung: C0 und C1 messen und verbessern

**Software Engineering · Hochschule Aalen · WiSe 2026/27** · zu den Folien „03 Code Coverage: C0 und C1 berechnen“

## Ziel

Schreiben Sie Tests, bis der Code in `src/` mit Branch-Messung **mindestens 85 %** erreicht. Gemessen wird wie in
der Vorlesung mit pytest-cov. Die Beispiele aus den Folien liegen in [`code_examples/coverage/`](code_examples/coverage/).

## Einrichten

Sie brauchen nur [uv](https://docs.astral.sh/uv/). Den Rest installiert uv beim ersten Lauf selbst: Python 3.14 (aus
`.python-version`) und pytest mit pytest-cov (Gruppe `dev` in `pyproject.toml`).

```bash
uv sync
uv run pytest
```

## Die Übung

In `src/coverage_improvement_exercise/` stehen zwei Module:

- **`discount.py`**, Funktion `calculate_discount()`: Rabatt aus Mitgliedschaft und Gutscheincode, mit mehreren
  `if`/`elif`-Ketten und einer Obergrenze von 50 %.
- **`sales.py`**, Funktion `analyze_sales_data()`: Verkaufsdaten auswerten, mit verschachtelten Schleifen, mehreren
  `continue` und Filtern.

Die Starter-Tests in `tests/` erreichen zusammen 54 % (`discount.py` 41 %, `sales.py` 61 %).

### Messen

Die Befehle von Folie 31, hier mit `--cov=src`: So misst pytest-cov nur den Produktivcode, nicht die Tests.

```bash
uv run pytest --cov=src --cov-report=term-missing
uv run pytest --cov=src --cov-branch --cov-report=term-missing
```

Der erste Befehl misst nur C0, der zweite C0 und C1. Für die Übung zählt der zweite. Lesen Sie den Bericht wie auf
Folie 32: `Miss` nennt die Zahl der Statements, die nie liefen, `BrPart` die Entscheidungen, von denen nur ein
Ausgang lief. `Cover` ist der kombinierte Wert aus Statements und Branches. Unter `Missing` stehen Zeilen (`31`)
und fehlende Kanten (`5->7`).

Jeder Lauf mit `--cov` schreibt zusätzlich einen HTML-Bericht (eingestellt in `pyproject.toml`). Öffnen Sie
`htmlcov/index.html` im Browser: Nie ausgeführte Zeilen sind rot, nur teilweise abgedeckte Entscheidungen gelb. Ein
Klick auf die Schaltfläche „run“ oben (oder die Taste r) färbt auch die ausgeführten Zeilen grün. Zeilen ohne
Statement, etwa Kommentare und Docstrings, bleiben immer ungefärbt.

### Vorgehen

Gehen Sie in den fünf Schritten von Folie 34 vor:

1. **Entscheidungen auflisten:** jedes `if`, `elif`, `for` und `while`.
2. **Beide Ausgänge erzeugen:** je ein Test für True und für False.
3. **Schleifen prüfen:** 0, 1 und viele Durchläufe, auch jedes `continue`.
4. **Alle Rückgabewege:** frühe Returns und Exceptions. Eine Exception testen Sie mit `pytest.raises`.
5. **Erneut messen:** Bericht lesen, Lücken schließen.

Jede rote Zeile ist eine Frage (Folie 39): Fehlt ein Test? Ist der Code überflüssig? Fehlt etwas in der Anforderung?
Lässt sich eine Zeile mit keiner Eingabe erreichen, ändern Sie den Code nicht. Begründen Sie es in einem Kommentar
in Ihrer Testdatei.

Denken Sie an Folie 35: 100 % heißt nicht fehlerfrei. Jeder Test prüft sein Ergebnis mit `assert`, ein Aufruf
allein zählt nicht.

So sieht ein Test für eine Exception aus:

```python
import pytest

from coverage_improvement_exercise.discount import calculate_discount


def test_negativer_betrag_wirft_valueerror():
    with pytest.raises(ValueError):
        calculate_discount(-100, False, None)
```

### Hinweise

**`calculate_discount()`:** Testen Sie jeden Gutscheincode (`SAVE20`, `SAVE10`, alles mit `VIP` am Anfang,
`LOYALTY`, ein unbekannter Code), jeweils für Mitglieder und Nichtmitglieder, und ungültige Beträge.

**`analyze_sales_data()`:** Testen Sie jeden `continue`-Pfad, alle drei Kundentypen (wholesale, premium,
regular), beide Filter (`min_quantity`, `category_filter`), fehlende oder ungültige Produkte und die
Umsatzschwellen 100 und 1000. Prüfen Sie auch, ob eine Kategorie neu angelegt oder ergänzt wird.

## Regeln

- Ändern Sie nichts in `src/`, schreiben Sie nur Tests in `tests/test_discount.py` und `tests/test_sales.py`.
- Alle Tests müssen grün sein. Coverage allein reicht nicht.
- Jeder Test hat eine aussagekräftige Assertion und einen Namen, der sagt, was er prüft, z. B.
  `test_grosshaendler_bekommt_15_prozent()` statt `test_1()`.

## CI

Bei jedem Push auf `main` und bei jedem Pull Request läuft `.github/workflows/ci.yml`, wie auf Folie 33:

```yaml
- name: Tests mit Coverage
  run: uv run pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=85
```

Liegt der kombinierte Wert unter 85 %, schlägt der Job fehl. Fertig sind Sie, wenn alle Tests grün sind und die
CI einen grünen Haken zeigt.

## Dateien

```text
coverage-improvement-exercise/
├── src/coverage_improvement_exercise/
│   ├── discount.py            Rabattberechnung (nicht ändern)
│   └── sales.py               Verkaufsanalyse (nicht ändern)
├── tests/
│   ├── test_discount.py       hier kommen Ihre Tests für discount.py hin
│   └── test_sales.py          hier kommen Ihre Tests für sales.py hin
├── code_examples/coverage/    alle Beispiele aus den Folien, mit eigener README
├── .github/workflows/ci.yml   CI mit Coverage-Schwelle
├── pyproject.toml             Projekt, Testwerkzeuge in der Gruppe dev
└── uv.lock                    genaue Versionen
```

## Dokumentation

- [pytest-cov](https://pytest-cov.readthedocs.io/)
- [coverage.py](https://coverage.readthedocs.io/)
- [uv](https://docs.astral.sh/uv/)
