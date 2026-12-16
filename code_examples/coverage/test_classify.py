from classify import classify


# Folie 36, erste Zeile: zwei Klassen, x > 0 und x < 0
def test_zwei_klassen():
    assert classify(5) == "pos"
    assert classify(-3) == "neg"


# Folie 36, zweite Zeile: alle drei Klassen
def test_drei_klassen():
    assert classify(5) == "pos"
    assert classify(-3) == "neg"
    assert classify(0) == "zero"


# Folie 36, dritte Zeile: die Grenzwerte -1, 0 und 1
def test_grenzwerte():
    assert classify(-1) == "neg"
    assert classify(0) == "zero"
    assert classify(1) == "pos"
