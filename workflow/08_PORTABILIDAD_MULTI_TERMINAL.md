# 08. Portabilidad: el Mismo Ritmo en Cualquier Terminal o Modelo

Objetivo: que Claude Code, Antigravity, Codex, Cursor, Gemini CLI o cualquier agente nuevo arranque con **la misma metodología** leyendo la misma fuente (este repositorio), sin duplicar texto ni inflar tokens.

## A. Una fuente, varios "adaptadores" (≤ 120 tokens cada uno)

| Herramienta | Archivo que lee al arrancar | Contenido recomendado |
| :--- | :--- | :--- |
| Claude Code | `CLAUDE.md` (global `~/.claude/` o del repo) | Bloque de [AGENT_BOOTSTRAP_RULE.md](./AGENT_BOOTSTRAP_RULE.md) |
| Antigravity | `.agents/rules/operating_system.md` | El mismo bloque |
| Codex / agentes genéricos | `AGENTS.md` | El mismo bloque |
| Cursor | `.cursorrules` o `.cursor/rules/` | El mismo bloque |
| Gemini CLI | `GEMINI.md` | El mismo bloque |

Regla: **el texto completo vive solo en `workflow/`**; los adaptadores contienen el bloque corto y el enlace al playbook. Si el bloque cambia, se actualiza en un solo lugar y se anota en [CHANGELOG.md](./CHANGELOG.md).

## B. Contrato mínimo que todo agente debe cumplir (Prueba de Arranque)
Al empezar una sesión nueva, el agente debe poder responder estas 5 preguntas leyendo solo `workflow/00` y el adaptador:
1. ¿Qué caja de herramientas está activa y cuál es el techo de tokens? (`Capa 0 + 1 caja`, `<= 40 %`)
2. ¿Qué acciones requieren aprobación explícita? (envíos, `git push`, contratos, producción)
3. ¿Cómo se prueba que algo está hecho? (compilación `0/0`, DOM, captura headless, informe del tester)
4. ¿Cuándo propone crear un skill? (proceso repetido `2–3` veces o avance verificable)
5. ¿Dónde registra tiempo y resultado? ([metricas/sesiones.csv](./metricas/sesiones.csv))

Si un modelo no responde las 5, el adaptador está mal o es demasiado largo: corregir antes de trabajar.

## C. Traspaso entre agentes o chats (sin pisarse)
- Antes de escribir, declarar la **carpeta de alcance**; no tocar salidas de otro chat.
- Dejar al terminar: qué se hizo, qué evidencia hay, qué queda pendiente (3 líneas) y la fila en `metricas/sesiones.csv`.
- Memoria persistente por proyecto: una nota por hecho, con **Por qué** y **Cómo aplicarlo**; sin secretos ni datos personales.

## D. Prueba de portabilidad (hacer una vez por herramienta nueva)
1. Clonar este repositorio en la máquina nueva.
2. Copiar el adaptador de la tabla A.
3. Pedirle al agente las 5 preguntas de B.
4. Registrar el resultado (`OK` / `ajustar`) en `metricas/sesiones.csv`.
