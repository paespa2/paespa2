# 06. Inventario de Configuración (Claude Code + Antigravity) — Sanitizado

> Foto de la configuración real al **2026-12-09**. Sin claves, tokens, correos, ids de cuenta ni rutas personales (`~` = carpeta de usuario). Sirve para que cualquier agente o computadora nueva reproduzca el entorno. Complementa a [02_PRESUPUESTO_TOKENS_Y_CUSTOMIZATIONS.md](./02_PRESUPUESTO_TOKENS_Y_CUSTOMIZATIONS.md) sin reemplazarlo.

---

## A. Dónde vive cada pieza de configuración

| Pieza | Claude Code | Antigravity IDE | Alcance |
| :--- | :--- | :--- | :--- |
| Reglas globales | `~/.claude/CLAUDE.md` | reglas globales del IDE | Todos los proyectos |
| Reglas del proyecto | `CLAUDE.md` en la raíz | `.agents/rules/*.md` | Solo ese repo |
| Skills de proyecto | `.claude/skills/` (si existe) | `.agents/skills/<nombre>/SKILL.md` | Solo ese repo |
| Subagentes | `.claude/agents/*.md` (frontmatter `name`, `description`, `tools`) | `define_subagent` | Repo o global |
| Workflows | — | `.agents/workflows/*.md` | Solo ese repo |
| Ajustes y hooks | `~/.claude/settings.json` | `~/.gemini/config/config.json` | Usuario |
| Servidores MCP | `.mcp.json` (proyecto) / `~/.claude.json` | `~/.gemini/config/mcp_config.json` | Proyecto / usuario |
| Plugins | `~/.claude/plugins/` + conectores de claude.ai | `config.json → plugins` (marketplace oficial) | Usuario |
| Memoria persistente | `~/.claude/projects/<proyecto>/memory/` | `~/.gemini/antigravity/knowledge/` | Por proyecto / usuario |

---

## B. Claude Code — estado medido

**Reglas globales (`~/.claude/CLAUDE.md`):** `4` reglas obligatorias = bootstrap de [AGENT_BOOTSTRAP_RULE.md](./AGENT_BOOTSTRAP_RULE.md) (cajas por capas, regla del 2–3, herencia sin regresión, seguridad y evidencia).

**`~/.claude/settings.json`:** solo `3` claves en uso:
- `agentPushNotifEnabled: true`
- `enableWorkflows: true`
- `hooks` (`4` eventos: `UserPromptSubmit`, `PostToolUse`, `PostToolUseFailure`, `Stop`) — todos instalados por el MCP de Roblox Studio (`StudioMCPHook`, `timeout 5 s`). No hay hooks propios de seguridad ni de métricas todavía (ver propuestas en [07](./07_CHECKLIST_INSTALACION_Y_SALUD_CLAUDE_CODE.md)).
- **No hay bloque `permissions`** (ni `allow` ni `deny`).

**Servidores MCP del proyecto de trading (`.mcp.json`):**

| Servidor | Transporte | Función | Autenticación |
| :--- | :--- | :--- | :--- |
| `terminal` | HTTP local `127.0.0.1` | Terminal MetaTrader 5: gráficos, Strategy Tester, informes, historial | Bearer local |
| `metaeditor` | HTTP local `127.0.0.1` | MetaEditor: compilar y editar MQL5 | Bearer local |
| `marketdata` | HTTP remoto (`metatrader.com`) | Búsqueda de símbolos, históricos, noticias | Bearer de cuenta |
| `playwright` | `npx @playwright/mcp` con perfil aislado | Navegador automatizado (MQL5 Freelance, verificación DOM) | Perfil dedicado |
| `graphify` | Python en `.venv` | Grafo de conocimiento del código (`graphify-out/graph.json`) | Ninguna |

**Conectores de claude.ai conectados:** Google Drive, Google Docs, Google Sheets, Canva, Claude Docs. **Pendientes de autorizar (no se usan hoy):** Gmail, Calendar, Slides y los de plugins (`Slack`, `Notion`, `Linear`, `Atlassian`, `Datadog`, `QuickBooks`, `Tableau`, etc.).

**Subagente del proyecto:** `revisor-mql5` (solo lectura: `Read, Grep, Glob`) — revisa propuestas antes y después de enviarlas.

**Skills y plugins visibles en una sesión:** además de los del proyecto (`generacion-ciclos-xauusd`, `mql5-signals-reverse-engineering`) hay familias de plugins de otros dominios (`marketing`, `engineering`, `design`, `productivity`, `quickbooks`, `tableau`, `signalwire`, `runway-api`, `superme`) que **no se usan en este flujo** y consumen contexto. Candidatos a desactivar por la Regla de Escalabilidad del [02](./02_PRESUPUESTO_TOKENS_Y_CUSTOMIZATIONS.md).

---

## C. Antigravity IDE — estado medido

- **Medidor de customizations:** `Rules 274/20.000 (1,4 %)` · `Skills 27.145 (135,7 %, 26 excluidos)` · `Subagents 176 (0,9 %)` · `MCP 1.385 (6,9 %)`. Plan de reducción a `~21 %` en el [02](./02_PRESUPUESTO_TOKENS_Y_CUSTOMIZATIONS.md).
- **Servidores MCP globales:** `Roblox_Studio`, `supabase`, `playwright`.
- **Plugins del marketplace oficial instalados (`15`):** `android-cli-plugin`, `chemistry`, `chrome-devtools-plugin`, `data-agent-kit-plugin`, `firebase`, `flutter`, `gcalendar`, `gemini-api`, `genomics`, `google-antigravity-sdk`, `google_maps_platform`, `modern-web-guidance-plugin`, `science-overview`, `scientific-literature`, `structural-biology`. Agrupados en las Cajas A–E del [02](./02_PRESUPUESTO_TOKENS_Y_CUSTOMIZATIONS.md).
- **Política de ejecución:** modo de revisión de artefactos `TURBO`, ejecución automática de comandos `EAGER`, **JavaScript del navegador desactivado**; permisos de red concedidos solo a `localhost` y a `3` dominios de trabajo. Revisar `EAGER` frente a la regla "nada externo sin aprobación" (ver [07](./07_CHECKLIST_INSTALACION_Y_SALUD_CLAUDE_CODE.md)).

---

## D. Reglas de proyecto (workspace de trading)

`.agents/rules/`: `operating_system.md` (bootstrap), `specialist_agents.md` (`4` agentes: `quant-researcher`, `mql5-prod-engineer`, `audit-risk-verifier`, `mql5-freelance-ops`), `graphify.md`. Detalle de roles en [03](./03_AGENTES_Y_RITMO_OPERATIVO.md).

---

## E. Cómo reproducir en una computadora nueva (orden)
1. Instalar Claude Code y verificar con `claude --version` + `claude doctor` ([07](./07_CHECKLIST_INSTALACION_Y_SALUD_CLAUDE_CODE.md)).
2. Copiar `plantillas/CLAUDE.global.example.md` a `~/.claude/CLAUDE.md`.
3. Copiar `plantillas/settings.global.example.json` a `~/.claude/settings.json` (revisar cada clave).
4. En cada proyecto, crear `.mcp.json` desde `plantillas/mcp.example.json` y **poner los secretos en variables de entorno**, nunca en el archivo.
5. Activar Capa 0 + la caja del proyecto ([02](./02_PRESUPUESTO_TOKENS_Y_CUSTOMIZATIONS.md)); registrar el primer punto en [metricas/sesiones.csv](./metricas/sesiones.csv).
