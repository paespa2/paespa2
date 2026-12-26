# Sistema Operativo de Trabajo con Agentes IA (`paespa2`)

Documentación portable, modular y **agnóstica de terminal o modelo** (compatible con Antigravity IDE, Claude Code, Codex, Cursor y Gemini CLI) para mantener el mismo **ritmo, calidad, seguridad y control de tokens** en cualquier sesión o computadora.

> **Seguridad pública:** Este paquete NO contiene claves, tokens, cuentas reales, datos personales sensibles ni lógica propietaria de estrategias. Es seguro para versionar en GitHub (`https://github.com/paespa2/paespa2.git`).

---

## Estructura del Sistema

| Archivo | Propósito |
| :--- | :--- |
| [00_INICIO_RAPIDO_AGENTE.md](./00_INICIO_RAPIDO_AGENTE.md) | **Punto de entrada universal (Bootstrap):** mapa de todas las cajas disponibles, regla de detección de procesos repetitivos y arranque de sesión. |
| [01_PROTOCOLO_VERIFICACION_Y_SEGURIDAD.md](./01_PROTOCOLO_VERIFICACION_Y_SEGURIDAD.md) | Filtro de 5 puertas para evaluar herramientas/repos antes de instalar + verificación obligatoria post-acción y protección de IP. |
| [02_PRESUPUESTO_TOKENS_Y_CUSTOMIZATIONS.md](./02_PRESUPUESTO_TOKENS_Y_CUSTOMIZATIONS.md) | Arquitectura escalable de **Caja de Herramientas por Capas** (`Capa 0` global + `5` Cajas bajo demanda) y control de tokens (`<= 40%`). |
| [03_AGENTES_Y_RITMO_OPERATIVO.md](./03_AGENTES_Y_RITMO_OPERATIVO.md) | Roles especialistas portables, coordinación entre múltiples chats/terminales sin pisarse y estándar de entrega. |
| [04_METRICAS_TIEMPOS_Y_CALIDAD.md](./04_METRICAS_TIEMPOS_Y_CALIDAD.md) | Tablero medible de tiempos, consumo de tokens, tasa de verificación y bitácora de mejora continua. |
| [05_HERENCIA_EVOLUTIVA_DE_SKILLS_Y_HERRAMIENTAS.md](./05_HERENCIA_EVOLUTIVA_DE_SKILLS_Y_HERRAMIENTAS.md) | **Herencia evolutiva versionada:** cómo convertir procesos repetitivos en skills, guardar historial (`history/` + `CHANGELOG.md`) y mejorar sin bajar calidad (compuerta de no-regresión + rollback). |
| [AGENT_BOOTSTRAP_RULE.md](./AGENT_BOOTSTRAP_RULE.md) | **Regla ligera copiable (`~120` tokens):** bloque listo para pegar en `.agents/rules/` o `CLAUDE.md` de cualquier repositorio para activar este sistema automáticamente. |
| [06_INVENTARIO_CONFIGURACION.md](./06_INVENTARIO_CONFIGURACION.md) | **Inventario sanitizado de la configuración** (Claude Code + Antigravity): dónde vive cada regla, skill, subagente, hook, MCP y plugin, y cómo reproducirlo en otra computadora. |
| [07_CHECKLIST_INSTALACION_Y_SALUD_CLAUDE_CODE.md](./07_CHECKLIST_INSTALACION_Y_SALUD_CLAUDE_CODE.md) | Checklist de instalación/actualización (claude doctor), brechas de seguridad y de presupuesto detectadas. |
| [08_PORTABILIDAD_MULTI_TERMINAL.md](./08_PORTABILIDAD_MULTI_TERMINAL.md) | Adaptadores por herramienta (CLAUDE.md, AGENTS.md, .cursorrules, GEMINI.md) y prueba de arranque de 5 preguntas para cualquier agente. |
| [09_MEMORIA_UNIVERSAL_GRAPHIFY.md](./09_MEMORIA_UNIVERSAL_GRAPHIFY.md) | Arquitectura de **Memoria Universal Temporal** en 2 capas (pública sanitizada vs. privada) con `tools/export_chat_timeline_graphify.py` y pasos obligatorios de proyecto nuevo. |
| [10_METODOLOGIA_BLOQUES_1_A_9.md](./10_METODOLOGIA_BLOQUES_1_A_9.md) | **Metodología Operativa por Bloques (Cola 1–9):** regla anti-dispersión (máximo 2 frentes activos), 3 bloques (A/B/C), puertas `RES`/`REA`, `Zero Blind Forks` y rutina semanal. |
| [11_VERSIONADO_CAUSAL_Y_LINAJE.md](./11_VERSIONADO_CAUSAL_Y_LINAJE.md) | **Versionamiento Causal por Resultados (`vMAJOR.MINOR.PATCH`):** ficha obligatoria Causa -> Solución -> Evidencia -> Estado, separación por proyecto y Cementerio de Errores Imperdonables. |
| [skills/](./skills/) | **7 Skills Evolutivos Portables (agnósticos de modelo):** `paespa-bloques-1-a-9`, `paespa-sqx-quant-lab`, `paespa-delegacion-claude-code`, `paespa-youtube-radar-y-forks`, `paespa-res-blueprint`, `paespa-versionado-causal`, `paespa-roblox-pro-pipeline`. |
| [plantillas/](./plantillas/) | Plantillas sanitizadas: settings.json, .mcp.json (secretos por variable de entorno), CLAUDE.global.md y líneas de .gitignore. |
| [metricas/](./metricas/README.md) | Registro append-only de sesiones (sesiones.csv): tiempos, entregables verificados, incidentes y mejoras. |
| [CHANGELOG.md](./CHANGELOG.md) | Historial de cambios del playbook (solo se agregan entradas). |

---

## Cómo iniciar cualquier agente / terminal nueva
1. Leer este `README.md` y los 4 módulos según la tarea (sin cargar documentación innecesaria).
2. Respetar los **límites duros**: cero acciones externas sin aprobación explícita, cero modificación de sistemas en producción, cierre inmediato de navegadores automatizados y verificación real de todo entregable.
3. Registrar tiempos, avances y cualquier ajuste de proceso en `04_METRICAS_TIEMPOS_Y_CALIDAD.md`.

---

## Auditoría de Herramientas GitHub Trending (2026-12-09) — Decisión Final

| Repositorio | Licencia / Estado | Decisión | Razón técnica y de seguridad |
| :--- | :---: | :---: | :--- |
| `cathrynlavery/diagram-design` | MIT · Activo | **✅ APROBAR (Instalar tras limpiar budget)** | Skill ligero sin binarios ni permisos de red/navegador; genera 54 tipos de diagramas HTML+SVG editoriales para reportes y entregas a clientes. |
| `mvanhorn/last30days-skill` | MIT · Activo | **⏸️ EN ESPERA** | Útil para minería social/Polymarket, pero depende de múltiples APIs/scrapers externos; no urgente mientras `search_web` cubra la necesidad. |
| `jackwener/OpenCLI` | Apache-2.0 · Activo | **❌ RECHAZAR (Seguridad)** | Requiere extensión de Chrome con acceso amplio a cookies/sesiones personales; mayor superficie de riesgo que Playwright MCP aislado. |
| `stablyai/orca` | MIT · Activo | **❌ RECHAZAR (Redundancia)** | Orquestación externa redundante con el flujo actual en Antigravity + Claude Code. |
| `RinDig/icm-architect` | MIT · Activo | **❌ RECHAZAR (Redundancia)** | Metodología de carpetas numeradas que ya aplicamos de forma nativa (`00_` a `09_`). |
| `andrewyng/openworker` | MIT · Activo | **❌ RECHAZAR (Redundancia)** | App de escritorio generalista sin ventaja concreta sobre el entorno actual. |
