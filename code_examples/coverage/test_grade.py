from grade import note


def test_a():
    assert note(95) == "A"


def test_b():
    assert note(80) == "B"


# Kein Test mit score < 0: Zeile `return "ungültig"` bleibt ungetestet
# und der False/True-Branch von `if score < 0` ist nur teilweise abgedeckt.
