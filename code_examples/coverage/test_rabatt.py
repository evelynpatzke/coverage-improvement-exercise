from rabatt import rabatt


# Folie 27: nur dieser eine Test. Welche zwei Tests bringen C0 und C1 auf 100 %?
def test_mitglied():
    assert rabatt(100, True) == 90
