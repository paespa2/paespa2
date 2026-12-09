# 07. Checklist de Instalación, Salud y Brechas de Configuración (Claude Code)

Contrastado el **2026-12-09** entre la guía oficial *Advanced setup* de Claude Code y la configuración real ([06](./06_INVENTARIO_CONFIGURACION.md)). Estado: ✅ cubierto · ⚠️ por verificar/decidir · ➕ propuesta (no aplicada).

---

## A. Instalación y actualización

| # | Punto de la guía oficial | Estado | Acción |
| :-: | :--- | :---: | :--- |
| 1 | Requisitos (Windows 10 1809+, 4 GB RAM, internet) | ✅ | Windows 11, cumple. |
| 2 | Instalación nativa (`irm https://claude.ai/install.ps1 \| iex`) o `winget install Anthropic.ClaudeCode` | ⚠️ | En PowerShell el comando `claude` **no se reconoce**: Claude Code se usa vía extensión de VS Code. Instalar el CLI para usar la **misma configuración en cualquier terminal**. |
| 3 | `claude --version` y `claude doctor` | ⚠️ | Ejecutar tras instalar y guardar el resultado en `metricas/sesiones.csv`. |
| 4 | Git para Windows (opcional, da Bash) | ✅ | Git ya instalado; si no detecta Bash: `env.CLAUDE_CODE_GIT_BASH_PATH` en `settings.json`. |
| 5 | Canal de actualización `autoUpdatesChannel` (`latest` / `stable`) | ➕ | Para trabajo con dinero real usar `"stable"` + `minimumVersion` = versión actual (evita degradar). |
| 6 | WinGet **no** actualiza solo | ⚠️ | Si se instala con WinGet: `winget upgrade Anthropic.ClaudeCode` cada semana (cierre dominical). |
| 7 | `DISABLE_AUTOUPDATER` / `DISABLE_UPDATES` | ✅ | No usar salvo congelar versión; documentar si se activa. |

## B. Autenticación y respaldo
- ✅ Autenticación por navegador; **nunca** pegar contraseñas, códigos 2FA ni tokens en un chat.
- ➕ **Respaldo antes de tocar nada:** copiar `~/.claude/CLAUDE.md`, `~/.claude/settings.json` y la carpeta `memory/` de cada proyecto a un repositorio **privado** (sin `.credentials.json`, `.claude.json`, `sessions/`, `file-history/`).
- ✅ Desinstalar **no** es necesario; si algún día se hace, la guía oficial borra `~/.claude` y `~/.claude.json` (pérdida de memoria e historial) → respaldar antes.

## C. Brechas de seguridad detectadas (prioridad alta)
1. ⚠️ **Secretos dentro de `.mcp.json` versionado.** Los `Authorization: Bearer …` de `terminal`, `metaeditor` y `marketdata` están en texto plano y el archivo está **rastreado por Git** en el repositorio del laboratorio. Acciones: (a) confirmar que ese repositorio es **privado**; (b) rotar/regenerar los tokens; (c) sacar los secretos a variables de entorno (`"Authorization": "Bearer ${MT_MCP_TOKEN}"`); (d) añadir `.mcp.json` a `.gitignore` y versionar solo `.mcp.example.json`. Plantilla en `plantillas/mcp.example.json`.
2. ⚠️ **Sin bloque `permissions`.** Añadir `deny` para lectura de credenciales y `ask` para operaciones externas (ver `plantillas/settings.global.example.json`).
3. ➕ **Sin hook que haga cumplir "nada externo sin aprobación".** Propuesta: hook `PreToolUse` sobre `Bash`/`PowerShell` que bloquee `git push` y pida confirmación; hoy la regla vive solo como texto en `CLAUDE.md`.
4. ⚠️ **Antigravity en `autoExecutionPolicy = EAGER`.** Contradice en la práctica la regla 4 del bootstrap; evaluar `AUTO` o exigir aprobación en comandos que toquen red o `git`.
5. ✅ Terminal MetaTrader conectado a cuenta **real**: nunca operar desde el agente; pruebas solo en Strategy Tester o demo.

## D. Brechas de presupuesto y orden
- ⚠️ Plugins de dominios no usados (marketing, QuickBooks, Tableau, SignalWire, Runway, SuperMe, etc.) visibles en Claude Code → desactivar los que no se usen (objetivo `Other Customizations <= 40 %`).
- ⚠️ Conectores de claude.ai pendientes de autorizar que no se usan: no autorizarlos "por si acaso" (cada uno añade herramientas y contexto).
- ➕ Medir en cada sesión: tiempo, nº de herramientas, tokens aproximados y resultado → [metricas/sesiones.csv](./metricas/sesiones.csv).

## E. Verificación de que quedó bien (Done = Evidencia)
- [ ] `claude --version` imprime versión.
- [ ] `claude doctor` sin errores de validación de `settings.json`.
- [ ] `git status` en este repositorio no muestra secretos (`git grep -nEi "bearer|api[_-]?key|token"` sin coincidencias reales).
- [ ] Medidor de customizations `<= 40 %` y `0` skills excluidos.
