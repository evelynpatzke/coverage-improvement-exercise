"""Demo-Modul: Was zählt als Statement für C0?

Dieser Modul-Docstring zählt NICHT als ausführbares Statement.
Importiert von test_was_zaehlt.py.
"""

import math  # Inline-Kommentar (zählt NICHT extra)


# Block-Kommentar Zeile A (zählt NICHT)
# Block-Kommentar Zeile B (zählt NICHT)


PI = round(math.pi, 2)  # Modul-Variable mit Inline-Kommentar


def deko(fn):
    return fn


@deko
def addiere(
    a,
    b=2,
):
    """Funktions-Docstring (zählt NICHT)."""
    # Kommentar im Funktionskörper (zählt NICHT)
    summe = a + b
    return summe


class Rechner:
    """Klassen-Docstring (zählt NICHT)."""

    LIMIT = 100  # Klassenattribut mit Inline-Kommentar

    def multipliziere(self, x, y):
        """Methoden-Docstring (zählt NICHT)."""
        return x * y


def nie_aufgerufen():
    """Diese Funktion wird im Testlauf nie aufgerufen."""
    wert = 1
    return wert


CONFIG = {
    "a": 1,
    "b": 2,
}
