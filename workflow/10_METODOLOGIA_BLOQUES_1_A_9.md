# 10 — Metodología Operativa por Bloques (Cola 1–9) y Anti-Dispersión

> **Propósito:** Sistema operativo estándar y reutilizable para gestionar múltiples frentes de ingeniería, investigación y operación con progreso medible, cero dispersión y productividad real (evitando la "productividad ruidosa" sin entregables verificados).
> **Seguridad pública:** Documento 100% sanitizado (sin cuentas, balances, credenciales ni lógica propietaria). Los números y detalles reales viven exclusivamente en el repositorio privado de memoria universal.

---

## 1. Regla Anti-Dispersión (El Núcleo del Sistema)

1. **Una sola cola numerada del `1` al `9`:** Todo proyecto o iniciativa ocupa una posición explícita de prioridad. Nada se gestiona "de memoria" ni en chats aislados.
2. **Máximo 2 frentes activos simultáneos por sesión:**
   - **1 frente delegado en paralelo:** Un agente de código (ej. **Claude Code** en **Proyectos de Code** con archivos/reglas persistentes) ejecutando un bloque completo con pruebas unitarias en copia aislada.
   - **1 frente interactivo:** Ejecutado por el operador + el agente coordinador (investigación, auditoría, navegación automatizada o decisiones de diseño).
3. **Cerrar ciclo antes de saltar:** Ningún frente se abandona a medias; debe quedar en uno de 3 estados explícitos:
   - `✅ Completado` (con evidencia verificable: tests, reporte o commit),
   - `⏳ En espera externa` (monitoreado por alertas/crons, sin intervención manual), o
   - `⏸️ Pausado estratégicamente` (documentando la condición exacta que lo reactiva).

---

## 2. Estructura de los 3 Bloques de Prioridad

| Bloque | Rango | Naturaleza del Trabajo | Regla Operativa |
| :--- | :---: | :--- | :--- |
| **BLOQUE A — Core y Flujo Principal** | `#1` – `#3` | Sistemas en producción, liquidez/caja, clientes y operaciones críticas. | Prioridad absoluta ante eventos reales. Si está corriendo en automático, **no se toca emocionalmente**. |
| **BLOQUE B — Multiplicadores de Ingeniería** | `#4` – `#6` | Motores propios, agentes IA, arquitectura reusable, memoria universal y forks auditados. | Se diseña con Blueprint introspectivo (`[Seen]`/`[Inferred]`/`[Unknown]` -> `BUILD.md`) y se delega en bloques probados a agentes de código. |
| **BLOQUE C — Expansión, Radar y Orden** | `#7` – `#9` | Investigación de tendencias, nuevos verticales, curación de repositorios y orden operativo. | Se ejecuta en bloques acotados cuando el Bloque A está en automático/espera y el Bloque B ya corre en paralelo. |

---

## 3. Puertas de Calidad Obligatorias (Cualquier Proyecto)

### Puerta 1 — Ingeniería Inversa Introspectiva antes de Construir (`RES` / `REA`)
Antes de delegar una mejora o producto nuevo:
1. Separar evidencia real **`[Seen]`**, diseño deducido **`[Inferred]`** e hipótesis por probar **`[Unknown]`**.
2. Generar un plano ejecutable (`BUILD.md`) con criterios objetivos de aceptación y pruebas de no-regresión.

### Puerta 2 — Cero Forks a Ciegas (`Zero Blind Forks`)
Antes de hacer fork o adoptar cualquier repositorio externo:
1. Revisar **licencia** (`MIT`, `Apache-2.0`, `BSD`).
2. Auditar manifiestos (`package.json`, `pyproject.toml`) verificando `0` scripts ocultos (`postinstall`) y `0` telemetría no autorizada.
3. Confirmar encaje directo en el Bloque A, B o C.

### Puerta 3 — Radar Técnico con Evidencia (Video -> Transcripción -> Auditoría)
Para evaluar contenido técnico de alto valor sin construir scrapers redundantes:
1. Seleccionar fuentes curadas -> extraer transcripción completa (`youtranscripts.com` vía Playwright MCP).
2. Filtrar señal real vs. hype -> auditar repositorios o métodos mencionados antes de integrarlos al ecosistema.

### Puerta 4 — Control de Privacidad en 2 Capas
- **Capa Privada:** Tablero Maestro con KPIs reales, historiales completos, Graphify y configuraciones locales (nunca secretos en texto plano).
- **Capa Pública (`paespa2/paespa2`):** Metodología portable, plantillas sanitizadas y portafolio técnico limpio.

---

## 4. Rutina de Control Semanal (15 Minutos)
1. Verificar salud y métricas reales del **Bloque A** (sin sobre-intervenir).
2. Revisar entregas, tests y no-regresión del **Bloque B**.
3. Actualizar el Tablero Maestro privado y ejecutar `graphify update .`.
4. Definir los **2 frentes activos** de la siguiente sesión (1 delegado + 1 interactivo).
