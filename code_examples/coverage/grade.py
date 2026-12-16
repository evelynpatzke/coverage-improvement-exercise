"""Notenberechnung – Beispiel für C0 und C1."""


def note(score):
    """Gibt die Note für eine Punktzahl zurück."""
    # Schutzklausel für ungültige Eingaben
    if score < 0:
        return "ungültig"
    if score >= 90:
        return "A"
    return "B"
