def rabatt(betrag, mitglied):
    if betrag <= 0:
        return 0
    if mitglied:
        return betrag * 0.9
    return betrag
