# 05. Herencia Evolutiva de Skills y Herramientas (Sin Perder Calidad ni Historial)

Este protocolo garantiza que cada mejora que logramos en un proyecto **se herede a futuras sesiones y otros proyectos**, conservando el historial de versiones anteriores y evitando cualquier retroceso en calidad.

---

## 1. Cuándo Crear un Nuevo Skill o Herramienta
Crea un skill o script reutilizable cuando se cumpla cualquiera de estas condiciones:
- **Repetición (Regla del 2–3):** un procedimiento se ejecuta igual o muy parecido `2–3` veces.
- **Error costoso evitado:** se resolvió un fallo sutil que no debe volver a ocurrir (ej. adjunto único en formularios web, comillas de compilación en PowerShell, verificación de requisitos ocultos antes de postular).
- **Flujo validado de punta a punta:** una secuencia demostró ahorrar tiempo y mantener `100%` de calidad.

---

## 2. Cómo Versionar sin Perder la Versión Anterior (Herencia Documentada)
Nunca sobrescribas a ciegas un skill o herramienta que ya funcionaba. Usa esta estructura ligera y legible por cualquier IA:

```text
<nombre-del-skill>/
├── SKILL.md              # Versión ACTIVA (siempre la mejor verificada, ej. v2.0)
├── CHANGELOG.md          # Qué cambió, por qué cambió y qué métrica mejoró
└── history/              # Respaldo intacto de versiones anteriores
    ├── SKILL_v1.0.md
    └── SKILL_v1.1.md
```

### Reglas de Versionado Semántico
- **`v1.0`:** primera versión funcional validada en al menos 1 caso real.
- **`v1.x` (mejora incremental):** corrige un borde, añade un chequeo o reduce tokens/tiempo manteniendo el mismo alcance.
- **`v2.0` (salto estructural):** rediseño del flujo o ampliación de capacidades.

---

## 3. Compuerta de No-Regresión ("Heredar sin Bajar Calidad")
Una versión nueva `v(N+1)` **solo reemplaza a `vN` como `SKILL.md` activo si cumple 4 condiciones**:
1. **Respaldo previo:** `vN` se guarda intacta en `history/SKILL_vN.md`.
2. **Prueba real verificada:** `v(N+1)` se probó en al menos 1 caso real con evidencia verificada (sin degradar precisión, seguridad ni cumplimiento de reglas).
3. **Presupuesto de tokens controlado:** no infla innecesariamente el tamaño del prompt/metadata.
4. **Registro en `CHANGELOG.md`:** queda documentado en 3 líneas:
   - *Qué fallaba o era lento en `vN`*
   - *Qué mejora introduce `v(N+1)`*
   - *Evidencia de que `v(N+1) >= vN` (y criterio de rollback si falla)*

> **Regla de Rollback:** Si en uso real `v(N+1)` introduce ambigüedad, errores o más fricción que `vN`, se revierte inmediatamente a `history/SKILL_vN.md` y se anota la lección en `CHANGELOG.md`.

---

## 4. Promoción Entre Proyectos (De Local a Global)
- **Nivel 1 — Proyecto (`.agents/skills/`):** nace y se prueba dentro del repositorio donde surgió la necesidad.
- **Nivel 2 — Promoción a Caja Temática:** si sirve en 2+ proyectos del mismo dominio, pasa a su Caja Temática.
- **Nivel 3 — Promoción a Capa 0 (Global):** si es útil en cualquier dominio (seguridad, verificación, organización, reportes, métricas), se promueve a Capa 0 y se versiona en el repositorio central (`paespa2/paespa2` → `workflow/`).
