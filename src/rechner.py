"""
Einfacher Taschenrechner - Beispielprojekt für Agents & Skills Demo.
"""


def addieren(a, b):
    """Addiert zwei Zahlen."""
    return a + b


def subtrahieren(a, b):
    """Subtrahiert b von a."""
    return a - b


def multiplizieren(a, b):
    """Multipliziert zwei Zahlen."""
    return a * b


def dividieren(a, b):
    """Dividiert a durch b."""
    if b == 0:
        raise ValueError("Division durch Null ist nicht erlaubt")
    return a / b


def potenz(basis, exponent):
    """Berechnet basis hoch exponent."""
    return basis ** exponent


def berechne(ausdruck: str) -> float:
    """
    Berechnet einen einfachen mathematischen Ausdruck.
    Unterstützt: +, -, *, /
    Beispiel: "10 + 5" -> 15.0
    """
    teile = ausdruck.split()
    if len(teile) != 3:
        raise ValueError(f"Ungültiger Ausdruck: '{ausdruck}'. Format: 'Zahl Operator Zahl'")

    a = float(teile[0])
    operator = teile[1]
    b = float(teile[2])

    operationen = {
        "+": addieren,
        "-": subtrahieren,
        "*": multiplizieren,
        "/": dividieren,
    }

    if operator not in operationen:
        raise ValueError(f"Unbekannter Operator: '{operator}'. Erlaubt: +, -, *, /")

    return operationen[operator](a, b)


if __name__ == "__main__":
    print("=== Taschenrechner ===")
    while True:
        eingabe = input("Rechnung eingeben (oder 'ende'): ")
        if eingabe.lower() == "ende":
            print("Auf Wiedersehen!")
            break
        try:
            ergebnis = berechne(eingabe)
            print(f"Ergebnis: {ergebnis}")
        except ValueError as fehler:
            print(f"Fehler: {fehler}")
