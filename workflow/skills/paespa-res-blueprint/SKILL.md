---
name: paespa-res-blueprint
description: Estudio introspectivo limpio estilo RES/REA (alextnetto/res + morluto/rea) etiquetando evidencia [Seen], diseño [Inferred] e hipótesis [Unknown] para generar un BUILD.md ejecutable antes de construir o mejorar PAESPA, Quant Lab o juegos Roblox. Activar cuando Pablo diga "disecciona este referente", "qué le falta frente a...", "busca información oficial de..." o "estudia qué es tendencia en...".
---

# Skill: Blueprint Introspectivo `RES`/`REA` -> `BUILD.md`

## Cuándo Activarlo (Lenguaje Natural del Usuario)
- *"disecciona este referente"*, *"qué nos falta frente a..."*, *"busca información oficial de todo lo que contiene..."*, *"estudia qué es tendencia en..."*.

## Metodología Obligatoria (Clean-Room)
1. **Investigación de Fuentes Oficiales / En Vivo:**
   - Consultar documentación oficial, APIs o inspección real (nunca inventar capacidades ni especificaciones).
2. **Etiquetado Estricto de Evidencia:**
   - **`[Seen]`:** Verificado directamente en documentación oficial, código o ejecución real.
   - **`[Inferred]`:** Decisión de arquitectura o diseño deducida.
   - **`[Unknown]`:** Hipótesis que requiere benchmark o prueba empírica antes de promover.
3. **Matriz de Brechas + Plano `BUILD.md`:**
   - Tabla comparativa: *Capacidad Referente | Estado Actual Nuestro | Brecha Exacta | Cómo Superarlo | Prioridad*.
   - Dividir la construcción en **Fases incrementales** listas para delegar a `Claude Code` o ejecutar con MCPs (`Roblox_Studio`, `Playwright`).
4. **Regla Clean-Room:** Extraer mecánicas, arquitectura y principios validados; nunca clonar propiedad intelectual, marcas ni assets ajenos.
5. **Ubicación:** Guardar en `paespa-cerebro-universal/docs/BLUEPRINTS/` y actualizar `graphify update .`.
