from c0_vs_c1 import verarbeite


def test_default():
    # Nur pruefen=True wird getestet: jedes Statement läuft -> C0 = 100 %,
    # aber der False-Branch von `if pruefen` fehlt -> C1 < 100 %.
    assert verarbeite("  hi  ") == "HI"
