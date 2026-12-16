from was_zaehlt import Rechner, addiere


def test_addiere():
    assert addiere(1) == 3


def test_multipliziere():
    assert Rechner().multipliziere(2, 3) == 6


# Hinweis: nie_aufgerufen() wird absichtlich NICHT getestet,
# um zu zeigen, dass die def-Zeile trotzdem als "covered" gilt
# (sie läuft beim Import), aber der Funktionskörper fehlt.
