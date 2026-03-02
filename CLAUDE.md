# Projekt: Agenten & Skills Demo

Dieses Projekt demonstriert die Verwendung von Custom Agents und Skills in Claude Code.

## Sprache

- Kommuniziere auf Deutsch
- Code-Kommentare auf Deutsch

## Projektstruktur

```
.claude/
  agents/          <- Custom Agents (werden mit @agent-name aufgerufen)
  skills/          <- Custom Skills (werden mit /skill-name aufgerufen)
src/               <- Beispiel-Quellcode
tests/             <- Tests
docs/              <- Dokumentation
```

## Verfügbare Agents

| Agent | Beschreibung | Aufruf |
|-------|-------------|--------|
| code-reviewer | Prüft Code auf Probleme und Best Practices | `@code-reviewer` |
| test-writer | Schreibt automatisch Tests | `@test-writer` |
| docs-generator | Erstellt Dokumentation | `@docs-generator` |
| security-checker | Prüft auf Sicherheitslücken | `@security-checker` |

## Verfügbare Skills

| Skill | Beschreibung | Aufruf |
|-------|-------------|--------|
| analyze | Analysiert die Projektstruktur | `/analyze` |
| refactor | Refaktorisiert Code | `/refactor` |
| explain | Erklärt Code verständlich | `/explain` |
| deploy-check | Prüft Deployment-Bereitschaft | `/deploy-check` |

## Conventions

- Python-Code folgt PEP 8
- Fehlerbehandlung ist Pflicht
- Kein Code ohne Tests
