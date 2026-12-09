# 03. Agentes Especialistas y Ritmo Operativo Multi-Terminal

## A. Roles Especialistas Portables (Mismo Estándar en Antigravity, Claude Code o CLI)

| Rol | Responsabilidad Principal | Regla de Oro |
| :--- | :--- | :--- |
| **1. Quant Researcher** | Experimentos reproducibles, backtesting con costos reales y cortes ciegos (`IS → OOS → Virgen`). | Cero lookahead, cero sobreajuste sin control, siempre guardar CSV/JSON + reporte verificable. |
| **2. Production Engineer** | Código de producción (MQL5 / Python / SQL), compilación limpia y scripts de despliegue. | Compilación `0 errors, 0 warnings`, aislamiento por Magic Number y cero cambios no autorizados en producción. |
| **3. Audit & Risk Verifier** | Verificación independiente de métricas, límites de drawdown, estrés y coherencia de reportes. | Nunca dar por bueno un número sin auditar fricción real, granularidad de lote y riesgo de ruina. |
| **4. Freelance & Career Ops** | Monitoreo de plataformas (MQL5, Workana, Computrabajo), borradores, registro de pipeline y banco de ideas. | Nunca enviar mensajes/postulaciones sin aprobación; actualizar siempre el registro JSON tras cada acción. |
| **5. Independent Reviewer (`revisor-mql5`)** | Auditoría previa y posterior de cada propuesta/mensaje al cliente (especificación literal, integridad, reglas de plataforma). | Veredicto estricto `APTO / CORREGIR`; comprobar siempre el DOM tras el envío (texto + adjuntos). |

---

## B. Protocolo de Trabajo Paralelo (2+ Chats o Terminales a la Vez)
Cuando operes en paralelo (ej. Chat A en investigación cuantitativa y Chat B en operaciones freelance / empleo / herramientas):
1. **Separación estricta de carpetas:** cada chat declara su alcance de escritura y **no toca** los scripts ni salidas del otro chat.
2. **Fuentes de verdad compartidas (solo lectura o append ordenado):**
   - Pipeline freelance: `04_RESEARCH_LAB/mql5_freelance_hub/active_pipeline_registry.json`
   - Banco de ideas: `04_RESEARCH_LAB/mql5_freelance_hub/BANCO_IDEAS_FREELANCE_PARA_ARBOLES.md`
   - Grafo de código: `graphify update .` tras modificar código fuente.
3. **Monitoreo inteligente:** tareas programadas en cadencia razonable (ej. cada `3` horas en MQL5) que revisan directamente hilos prioritarios y cierran el navegador al terminar.

---

## C. Ritmo Diario Recomendado (Compatible con Universidad)
- **Bloque Mañana / Entre clases (15 min):** revisar alertas del monitor de 3h (MQL5) y correo/WhatsApp (Computrabajo/Workana). Responder primero leads calientes con respuesta de cliente.
- **Bloque Tarde / Noche (60–90 min):** foco profundo en 1 sola prioridad (entregar pedido adjudicado, optimizar cartera/investigación o enviar tanda corta de `2–3` propuestas auditadas).
- **Cierre Semanal (domingo, 20 min):** revisar presupuesto de tokens (`<= 40%`), limpiar archivos temporales, actualizar métricas en `04_METRICAS_TIEMPOS_Y_CALIDAD.md` y respaldar en Git.
