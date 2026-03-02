# Claude Code - Agents & Skills Demo

Dieses Projekt zeigt, wie man Custom Agents und Skills in Claude Code einrichtet und verwendet.

## Projektstruktur

```
.claude/
├── agents/                     # Custom Agents
│   ├── code-reviewer.md        # Prüft Code auf Probleme
│   ├── test-writer.md          # Schreibt automatisch Tests
│   ├── docs-generator.md       # Erstellt Dokumentation
│   └── security-checker.md     # Prüft Sicherheitslücken
├── skills/                     # Custom Skills
│   ├── analyze.md              # Projektanalyse
│   ├── refactor.md             # Code-Refactoring
│   ├── explain.md              # Code-Erklärungen
│   └── deploy-check.md         # Deployment-Prüfung
src/
├── rechner.py                  # Beispiel: Taschenrechner
└── datenverwaltung.py          # Beispiel: Datenverwaltung
CLAUDE.md                       # Projektweite Anweisungen
```

## So verwendest du die Agents

Agents sind spezialisierte Helfer, die du in Claude Code über `@agent-name` aufrufst. Sie erscheinen automatisch, wenn du in einem Projekt mit `.claude/agents/` arbeitest.

| Agent | Aufruf | Beschreibung |
|-------|--------|-------------|
| Code Reviewer | `@code-reviewer` | Prüft Code auf Probleme |
| Test Writer | `@test-writer` | Schreibt automatisch Tests |
| Docs Generator | `@docs-generator` | Erstellt Dokumentation |
| Security Checker | `@security-checker` | Prüft Sicherheitslücken |

**Beispiele:**

```
@code-reviewer    "Prüfe den Code in src/"
@test-writer      "Schreibe Tests für rechner.py"
@docs-generator   "Dokumentiere das Projekt"
@security-checker "Prüfe die Sicherheit"
```

## So verwendest du die Skills

Skills sind wiederverwendbare Aktionen, die du mit `/skill-name` aufrufst.

| Skill | Aufruf | Beschreibung |
|-------|--------|-------------|
| Analyze | `/analyze` | Projektstruktur analysieren |
| Refactor | `/refactor` | Code verbessern |
| Explain | `/explain` | Code erklären lassen |
| Deploy Check | `/deploy-check` | Deployment-Bereitschaft prüfen |

## Tipps

1. **Agents** sind ideal für umfangreiche, eigenständige Aufgaben
   (z.B. vollständiger Code-Review, Tests schreiben)

2. **Skills** sind ideal für schnelle, wiederholbare Aktionen
   (z.B. "erkläre diese Funktion", "refaktorisiere das")

3. Du kannst **Agents und Skills kombinieren:**
   - Erst `/analyze` um das Projekt zu verstehen
   - Dann `@code-reviewer` für einen Review
   - Dann `@test-writer` für fehlende Tests
   - Zum Schluss `/deploy-check`

4. `CLAUDE.md` enthält projektweite Anweisungen, die Claude bei jeder Konversation automatisch liest.
