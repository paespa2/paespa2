# CHANGELOG — workflow/

Solo se agregan entradas. Ningún documento previo fue modificado ni archivado.

## 2026-12-09 — Ampliación: configuración, portabilidad y medición (aditiva)
- **Qué faltaba:** inventario real de la configuración (Claude Code + Antigravity), contraste con la guía oficial de instalación, adaptadores por herramienta, plantillas y registro de métricas por sesión.
- **Qué se agrega:** `06_INVENTARIO_CONFIGURACION.md`, `07_CHECKLIST_INSTALACION_Y_SALUD_CLAUDE_CODE.md`, `08_PORTABILIDAD_MULTI_TERMINAL.md`, `plantillas/` (`settings`, `mcp`, `CLAUDE.global`, `gitignore`), `metricas/` (`sesiones.csv` + `README.md`) y este `CHANGELOG.md`.
- **Evidencia / criterio de no regresión:** los archivos `00`–`05` y `AGENT_BOOTSTRAP_RULE.md` quedan intactos; `workflow/README.md` solo recibió `6` filas nuevas en su tabla de estructura (aprobado por el usuario), sin tocar lo existente (verificado con `git diff`). Rollback: `git revert` del commit de esta ampliación.
- **Regla nueva propuesta (pendiente de aprobación):** quinta regla del bootstrap (medición por sesión), incluida solo en `plantillas/CLAUDE.global.example.md`; el `AGENT_BOOTSTRAP_RULE.md` original no se tocó.
