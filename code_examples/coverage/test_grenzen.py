from grenzen import beide_positiv, merke


# Teilbedingungen: Diese zwei Fälle bringen 100 % C1, aber y > 0 war nie False.
def test_beide_positiv():
    assert beide_positiv(1, 1) is True
    assert beide_positiv(-1, 1) is False


# Zustand: Ein einziger Test bringt 100 %. Der zweite Aufruf merke(2) liefert [1, 2].
def test_merke():
    assert merke(1) == [1]
