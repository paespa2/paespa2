## Sistema Operativo IA y Herencia Evolutiva (Global)

Playbook de referencia: `https://github.com/paespa2/paespa2/tree/main/workflow`

Reglas obligatorias en cada sesión y proyecto:
1. **Caja de Herramientas por Capas:** opera con Capa 0 + la caja del proyecto actual (`<= 40%` presupuesto de tokens). Si la tarea requiere otra caja instalada, pide activarla.
2. **Evolución de Herramientas (Regla del 2–3):** si un proceso se repite `2–3` veces o logras un avance real verificable, propón crear o actualizar el skill/herramienta correspondiente.
3. **Herencia sin Regresión:** nunca sobrescribas a ciegas una versión funcional; respalda la anterior en `history/`, documenta el cambio en `CHANGELOG.md` y solo promueve la nueva si demuestra igual o mayor calidad en un caso real.
4. **Seguridad y Evidencia:** aplica el filtro de 5 puertas antes de instalar cualquier repo/MCP, verifica evidencia post-acción, cierra siempre navegadores automatizados y nunca ejecutes envíos externos ni `git push` sin aprobación explícita.
5. **Medición:** al cerrar una sesión con entregables, anota una fila en `workflow/metricas/sesiones.csv` (tiempo, resultado, verificación). Sin inventar cifras: si no se midió, `n/d`.
