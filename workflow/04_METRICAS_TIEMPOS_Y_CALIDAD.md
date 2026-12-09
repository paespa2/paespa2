# 04. Métricas de Tiempos, Avances, Tokens y Calidad

Lo que no se mide se degrada. Esta plantilla permite auditar cada semana si el sistema está ganando velocidad **sin bajar calidad**.

---

## A. KPIs Semanales del Sistema Operativo

| Indicador | Meta Estándar | Cómo se mide |
| :--- | :---: | :--- |
| **Presupuesto de Customizations** | `<= 40%` (`0` skills excluidos) | Medidor de Customizations del IDE. |
| **Tasa de Compilación Limpia** | `100%` (`0 errors, 0 warnings`) | Log real de MetaEditor / tests unitarios. |
| **Verificación Post-Envío (Freelance)** | `100%` | Comprobación DOM de texto, presupuesto, plazo y adjuntos. |
| **Tiempo medio por propuesta auditada** | `<= 5 min` | Desde lectura literal de especificación hasta publicación verificada. |
| **Incidentes de seguridad / ventanas abiertas** | `0` | Cero envíos sin aprobación, cero filtración de IP, cero Chrome abierto. |
| **Conversión Freelance (Respuestas / Adjudicaciones)** | Seguimiento semanal | `active_pipeline_registry.json`. |

---

## B. Bitácora Semanal (Registro Base)

| Semana | Foco Principal | Entregables Verificados | Budget Tokens | Tiempo Aprox. | Calidad / Incidentes | Mejora Aplicada |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **2026-W49** *(Dic 3–9)* | MQL5 Freelance + Auditoría Computrabajo/Workana + Playbook IA | `8` propuestas MQL5 verificadas, demo 7D Exness `demo cliente` (`0` err), banco de `9` ideas, auditoría de `168` skills | `143.5%` *(pendiente aplicar limpieza a `~21%`)* | ~4.5h repartidas | `100%` verificado; se detectó y corrigió adjunto único en `demo cliente` y respuesta oculta sin campana | Monitor cada `3h` con lectura directa de hilos + regla de limpieza de plugins |
| **2026-W50** | *(Pendiente)* | | | | | |
