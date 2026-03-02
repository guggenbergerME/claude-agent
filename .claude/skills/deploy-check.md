# Skill: Deployment-Check

Prüfe ob das Projekt bereit für ein Deployment ist.

## Anleitung

1. **Abhängigkeiten prüfen:**
   - Sind alle Dependencies definiert? (package.json, requirements.txt, etc.)
   - Gibt es veraltete oder unsichere Pakete?

2. **Konfiguration prüfen:**
   - Gibt es Beispiel-Konfigurationen? (.env.example, config.example)
   - Sind keine Secrets im Code?
   - Sind Umgebungsvariablen dokumentiert?

3. **Build prüfen:**
   - Lässt sich das Projekt bauen?
   - Gibt es Lint-Fehler oder Warnungen?

4. **Tests prüfen:**
   - Existieren Tests?
   - Laufen alle Tests erfolgreich?

5. **Dokumentation prüfen:**
   - Gibt es eine README?
   - Sind Setup-Schritte dokumentiert?

## Ausgabe

Erstelle eine Checkliste mit Status (bestanden/nicht bestanden/nicht zutreffend) für jeden Punkt.
