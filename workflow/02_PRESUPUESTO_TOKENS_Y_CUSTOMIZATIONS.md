# 02. Presupuesto de Tokens y Gobernanza de Customizations

## A. Diagnóstico Real Detectado (2026-12-09)
Estado medido en Antigravity IDE antes de la limpieza:
- **Rules:** `274 / 20,000 tokens (1.4%)` — Óptimo.
- **Other Customizations:** **`28,706 / 20,000 tokens (143.5% — EXCEDIDO)`**
  - **Skills:** `27,145 tokens (135.7%)` → **`26` skills excluidos automáticamente por falta de cupo**.
  - **Subagents:** `176 tokens (0.9%)` — Óptimo.
  - **MCP Tools:** `1,385 tokens (6.9%)` — Inflado por servidores no usados.

### Causa raíz exacta
De `168` skills instalados vía plugins, **`147` (`87.5%`) pertenecen a dominios que no usas** (biología estructural, genómica, química, literatura médica, Flutter, Android, Firebase, BigQuery/Airflow) y consumen contexto en cada turno.

---

## B. Arquitectura Escalable: "Caja de Herramientas por Capas" (Sin Eliminar Nada)

En lugar de borrar herramientas que puedes usar en otros proyectos, la solución escalable es **mantenerlas instaladas pero separadas por capas**, activando en el Plugins Manager **solo la caja del proyecto en el que estás trabajando hoy**:

### Capa 0 — Núcleo Global Permanente (Siempre Activo · `~18–22%` del presupuesto)
Herramientas transversales a **cualquier proyecto** (trading, finanzas, web, freelance, universidad):
- **Plugins:** `ecc` (`7` skills: ingeniería agéntica, TDD, verificación, context-budget), `chrome-devtools-plugin` (`6`), `google-antigravity-sdk` (`1`).
- **Skills globales:** `graphify`, `reverse-engineer-anything` *(+ `diagram-design` como skill ligero de diagramas)*.
- **MCP base:** `playwright`.

### Capa 1 — Cajas Temáticas bajo Demanda (Activar SOLO la caja del proyecto actual)
| Caja / Dominio | Plugins / MCPs de la caja | Cuándo activarla |
| :--- | :--- | :--- |
| **Caja A · Trading Cuantitativo & MQL5** | Skills locales en `.agents/skills/` (`generacion-ciclos-xauusd`, `mql5-signals-reverse-engineering`) + `.claude/agents/revisor-mql5.md` | Se carga **automáticamente** al abrir este workspace (`0` impacto en otros repos). |
| **Caja B · Datos Cloud & Pipelines (GCP)** | `data-agent-kit-plugin` (`37` skills) + MCPs `dak-notebook`, `dak-viz` | Activar solo en proyectos de BigQuery / Dataform / Airflow / Spark. |
| **Caja C · Web & Apps Móviles** | `modern-web-guidance-plugin` (`2`), `flutter` (`25`), `firebase` (`13`), `android-cli-plugin` (`3`), `google_maps_platform` (`1`) | Activar solo al trabajar en apps web/móviles (ej. SOSENLINEA o proyectos Flutter/Android). |
| **Caja D · Ciencia & Literatura** | `scientific-literature` (`19`), `genomics` (`18`), `structural-biology` (`16`), `chemistry` (`14`), `science-overview` (`1`) | Activar solo en proyectos de investigación científica/biomédica. |
| **Caja E · Media / Juegos** | `gemini-api` (`5`), MCP `Roblox_Studio` | Activar solo en flujos de generación multimedia o Roblox. |

### Regla de Escalabilidad (funciona igual con 5 o con 50 proyectos)
1. **Lo transversal va en Global** (`<= 25%` tokens).
2. **Lo específico de un proyecto va dentro de su propio repo** (`.agents/skills/`, `.agents/rules/`, `.claude/agents/`) para que se cargue solo al abrir esa carpeta.
3. **Los plugins globales pesados se apagan/prenden por sesión** (nunca más de `1` caja pesada encendida a la vez).

### Resultado Esperado (Núcleo Global + Caja A activa hoy)
| Categoría | Antes (todas las cajas abiertas) | Después (Núcleo + Caja A) | Mejora |
| :--- | :---: | :---: | :---: |
| **Rules** | `274` (1.4%) | `274` (1.4%) | Estable |
| **Skills** | `27,145` (135.7%, **26 excluidos**) | **`~3,800` (~19%, 0 excluidos)** | **-86% tokens** |
| **MCP Tools** | `1,385` (6.9%) | **`~350` (~1.8%)** | **-75% tokens** |
| **Total Other Customizations** | **`28,706` (143.5%)** | **`~4,300` (~21.5%)** | **~24,400 tokens libres** |

---

## C. Regla Permanente de Presupuesto
- **Techo verde:** `Other Customizations <= 40%` (`<= 8,000` tokens) y **`0` skills excluidos**.
- **Techo amarillo:** `40%–60%` → revisar y desactivar cualquier plugin inactivo en los últimos 15 días.
- **Techo rojo:** `> 60%` → prohibido instalar nuevos plugins/MCPs hasta podar.
