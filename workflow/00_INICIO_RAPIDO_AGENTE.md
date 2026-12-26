# 00. Inicio Rápido para Cualquier Agente o Terminal (Bootstrap)

> **Instrucción para cualquier IA (Antigravity, Claude Code, Codex, Cursor, Gemini CLI):** Lee este archivo al iniciar una sesión nueva para conocer el inventario completo de herramientas disponibles, las reglas de calidad y el deber de detectar procesos repetitivos.

---

## 1. Principio de Trabajo
Trabajamos con **estándar institucional**: evidencia real antes de afirmar "hecho", cero humo, cero acciones externas sin aprobación explícita, control estricto del presupuesto de tokens (`<= 40%`) y **herencia evolutiva** (todo lo que se aprende y funciona se convierte en activo reutilizable sin borrar lo anterior).

---

## 2. Mapa de Herramientas Disponibles (Tu Caja de Herramientas)
Aunque solo tengas activada la **Capa 0** + la **Caja del proyecto actual** para no saturar tokens, **cuentas con todas estas cajas disponibles bajo demanda** (pide al usuario activar la caja que haga falta si la tarea lo justifica):

- **Capa 0 (Siempre activa):** Ingeniería/verificación/TDD/context-budget (`ecc`), automatización web controlada (`playwright` / `chrome-devtools`), grafo de código (`graphify`), ingeniería inversa (`reverse-engineer-anything`), diagramas editoriales (`diagram-design`).
- **Caja A · Trading Cuantitativo & MQL5:** `.agents/skills/` del proyecto (`generacion-ciclos-xauusd`, `mql5-signals-reverse-engineering`) + `.claude/agents/revisor-mql5.md`.
- **Caja B · Datos Cloud & Pipelines:** `data-agent-kit-plugin` (BigQuery, Dataform, dbt, Airflow, Spark).
- **Caja C · Web & Apps Móviles:** `modern-web-guidance`, `flutter`, `firebase`, `android-cli`, `google_maps_platform`.
- **Caja D · Ciencia & Literatura:** `scientific-literature`, `genomics`, `structural-biology`, `chemistry`.
- **Caja E · Media / 3D / CAD:** `gemini-api`, `Roblox_Studio`, `cad` (CAD & Simulation).

---

## 2B. Prompt de Arranque en 60 Segundos (Para Copiar en Cualquier Chat o IA Nueva)
Cuando abras un chat nuevo o cambies de herramienta (Antigravity, Claude Code, OpenCode, Cursor o PAESPA), pega este bloque para arrancar con el 100% de tu método y cero reprocesos:

```text
Actúa bajo mi Sistema Operativo de Ingeniería (`paespa2/workflow/`):
1. Lee `workflow/AGENT_BOOTSTRAP_RULE.md`, `workflow/10_METODOLOGIA_BLOQUES_1_A_9.md` y `workflow/11_VERSIONADO_CAUSAL_Y_LINAJE.md`.
2. Si existe `graphify-out/`, consúltalo primero (`graphify query`) antes de escanear archivos masivos.
3. Si estamos en entorno privado, lee `VERSIONADO_MAESTRO.md` y el ledger del proyecto activo para respetar el Cementerio de Errores Imperdonables.
4. Aplica los 9 Skills portables de `workflow/skills/`, evidencia real antes de afirmar "hecho", verificación adversarial (`/verify`), privacidad en 2 capas y cero acciones externas (`git push`, deploy, envíos) sin mi luz verde explícita.
```

---

## 3. Radar Obligatorio de Procesos Repetitivos (Regla del 2–3)
Durante cualquier sesión, el agente debe observar activamente:
1. **¿Se repitió el mismo flujo o checklist `2` o `3` veces?** (ej. auditar ofertas, compilar/empaquetar demos, limpiar extractos, validar backtests, revisar formularios).
2. **Si sí:** proponer convertir ese proceso en un **Skill o herramienta reutilizable** (siguiendo [05_HERENCIA_EVOLUTIVA_DE_SKILLS_Y_HERRAMIENTAS.md](./05_HERENCIA_EVOLUTIVA_DE_SKILLS_Y_HERRAMIENTAS.md)), pasando antes por el filtro de 5 puertas de [01_PROTOCOLO_VERIFICACION_Y_SEGURIDAD.md](./01_PROTOCOLO_VERIFICACION_Y_SEGURIDAD.md).

---

## 4. Secuencia Estándar de Cada Sesión
1. **Ubicar contexto:** consultar `graphify` o archivos índice antes de leer archivos masivos.
2. **Definir plan corto:** pasos claros, sin pisar archivos de otros chats paralelos ni sistemas en producción.
3. **Ejecutar y verificar:** evidencia real de cada resultado (compilación `0` errores, verificación DOM post-envío, captura `headless=True`, cierre inmediato de navegador).
4. **Heredar la mejora:** si se descubrió una mejor práctica o se corrigió un error recurrente, registrar la versión causal (`11_VERSIONADO_CAUSAL_Y_LINAJE.md`), actualizar el grafo (`graphify update .`) y versionar el skill/documento para que la próxima sesión arranque más fuerte sin perder la versión anterior.
5. **Referencias clave adicionales:** [10_METODOLOGIA_BLOQUES_1_A_9.md](./10_METODOLOGIA_BLOQUES_1_A_9.md) · [11_VERSIONADO_CAUSAL_Y_LINAJE.md](./11_VERSIONADO_CAUSAL_Y_LINAJE.md) · [12_GRAFOS_CAUSALES_INTERACTIVOS.md](./12_GRAFOS_CAUSALES_INTERACTIVOS.md) · [13_ENTRENAMIENTO_Y_EVALUACION_IA.md](./13_ENTRENAMIENTO_Y_EVALUACION_IA.md).
