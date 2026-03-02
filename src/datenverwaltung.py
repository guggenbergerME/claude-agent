"""
Einfache Datenverwaltung mit JSON-Dateien - Beispielprojekt für Agents & Skills Demo.
"""

import json
import os
from datetime import datetime


DATEN_VERZEICHNIS = "daten"


def sicherstellen_verzeichnis():
    """Erstellt das Datenverzeichnis falls es nicht existiert."""
    os.makedirs(DATEN_VERZEICHNIS, exist_ok=True)


def speichern(name: str, daten: dict) -> str:
    """
    Speichert Daten als JSON-Datei.
    Gibt den Dateipfad zurück.
    """
    sicherstellen_verzeichnis()
    daten["_gespeichert_am"] = datetime.now().isoformat()
    dateipfad = os.path.join(DATEN_VERZEICHNIS, f"{name}.json")

    with open(dateipfad, "w", encoding="utf-8") as datei:
        json.dump(daten, datei, ensure_ascii=False, indent=2)

    return dateipfad


def laden(name: str) -> dict:
    """Lädt Daten aus einer JSON-Datei."""
    dateipfad = os.path.join(DATEN_VERZEICHNIS, f"{name}.json")

    if not os.path.exists(dateipfad):
        raise FileNotFoundError(f"Datei nicht gefunden: {dateipfad}")

    with open(dateipfad, "r", encoding="utf-8") as datei:
        return json.load(datei)


def auflisten() -> list[str]:
    """Listet alle gespeicherten Datensätze auf."""
    sicherstellen_verzeichnis()
    dateien = os.listdir(DATEN_VERZEICHNIS)
    return [os.path.splitext(d)[0] for d in dateien if d.endswith(".json")]


def loeschen(name: str) -> bool:
    """Löscht einen Datensatz. Gibt True zurück wenn erfolgreich."""
    dateipfad = os.path.join(DATEN_VERZEICHNIS, f"{name}.json")

    if not os.path.exists(dateipfad):
        return False

    os.remove(dateipfad)
    return True


if __name__ == "__main__":
    # Beispiel-Nutzung
    speichern("beispiel", {
        "name": "Max Mustermann",
        "alter": 30,
        "hobbys": ["Programmieren", "Lesen"]
    })

    alle = auflisten()
    print(f"Gespeicherte Datensätze: {alle}")

    daten = laden("beispiel")
    print(f"Geladene Daten: {daten}")
