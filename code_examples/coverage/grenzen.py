"""Folie 11: Was der Kontrollflussgraph nicht sieht."""


def beide_positiv(x, y):
    if x > 0 and y > 0:
        return True
    return False


def merke(x, liste=[]):
    liste.append(x)
    return liste
