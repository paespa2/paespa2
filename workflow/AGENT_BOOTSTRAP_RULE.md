# Plantilla de Regla Automática para Cualquier Proyecto (`~120` tokens)

Copia el bloque inferior en `.agents/rules/operating_system.md` (Antigravity) o al final de `CLAUDE.md` / `.cursorrules` en **cualquier repositorio nuevo** para que cada agente herede automáticamente tu metodología, seguridad y obligación de evolucionar herramientas.

---

```markdown
## Sistema Operativo IA y Herencia Evolutiva

Playbook de referencia: `https://github.com/paespa2/paespa2/tree/main/workflow`

Reglas obligatorias en cada sesión:
1. **Caja de Herramientas por Capas:** opera con Capa 0 + la caja del proyecto actual (`<= 40%` presupuesto de tokens). Si la tarea requiere otra caja instalada, pide activarla.
2. **Evolución de Herramientas (Regla del 2–3):** si un proceso se repite `2–3` veces o logras un avance real verificable, propón crear o actualizar el skill/herramienta correspondiente.
3. **Herencia sin Regresión:** nunca sobrescribas a ciegas una versión funcional; respalda la anterior en `history/`, documenta el cambio en `CHANGELOG.md` y solo promueve la nueva si demuestra igual o mayor calidad en un caso real.
4. **Seguridad y Evidencia:** aplica el filtro de 5 puertas antes de instalar cualquier repo/MCP, verifica evidencia post-acción, cierra siempre navegadores automatizados y nunca ejecutes envíos externos ni `git push` sin aprobación explícita.
```
