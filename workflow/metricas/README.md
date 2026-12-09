# Métricas de sesiones

`sesiones.csv` es el registro **append-only** (solo se agregan filas; no se editan ni borran las anteriores) que alimenta los KPIs de [04_METRICAS_TIEMPOS_Y_CALIDAD.md](../04_METRICAS_TIEMPOS_Y_CALIDAD.md).

| Columna | Qué anotar |
| :--- | :--- |
| `fecha` | AAAA-MM-DD |
| `proyecto` | Repositorio o área (laboratorio, freelance, universidad, drive/correo) |
| `herramienta` | claude-code, antigravity, codex, etc. |
| `foco` | Una sola prioridad de la sesión |
| `duracion_min` | Minutos reales o `n/d` |
| `tokens_o_contexto` | % del medidor de customizations o tokens de la sesión, o `n/d` |
| `entregables_verificados` | Qué quedó terminado **y comprobado** |
| `evidencia` | Log, informe, captura o archivo que lo prueba |
| `incidentes` | Número de incidentes de seguridad/calidad |
| `mejora_aplicada` | Ajuste de proceso resultante (Regla del 2–3) |

**Regla de honestidad:** si no se midió, escribir `n/d`; nunca estimar para llenar la celda.

**Cierre semanal (domingo):** resumir las filas de la semana en la bitácora de `04_METRICAS_TIEMPOS_Y_CALIDAD.md` (nueva fila de semana; no reescribir las anteriores).
