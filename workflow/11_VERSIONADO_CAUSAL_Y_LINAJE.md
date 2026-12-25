# 11 — Versionamiento Causal y Linaje por Resultados (`vMAJOR.MINOR.PATCH`)

> **Propósito:** Estándar agnóstico de modelo y portable para clasificar versiones de cualquier motor, plantilla, cartera, modelo IA o metodología **por causa, efecto y evidencia verificada**, evitando caer en reprocesos o repetir errores ya resueltos.
> **Privacidad:** Documento público sanitizado (`paespa2/paespa2`). Los registros históricos con cifras, cuentas o activos reales viven exclusivamente en el repositorio privado (`docs/VERSIONADO/`).

---

## 1. Por qué SemVer tradicional no basta en ingeniería con agentes IA

Un número de versión suelto (`v2`, `v9`, `PRO`) no explica **qué fallo real obligó al cambio** ni **qué prueba demostró que la versión nueva es superior**. Sin linaje causal, un agente nuevo puede:
- Re-introducir un método ya refutado (p. ej., backtesting sin latencia o sin costes reales).
- Re-ejecutar una hipótesis ya descartada gastando horas y tokens.
- Confundir archivos legacy con estándares de producción vigentes.

---

## 2. Reglas de Clasificación (`vMAJOR.MINOR.PATCH`)

| Nivel | Formato | Cuándo Incrementar |
| :--- | :---: | :--- |
| **MAJOR** | `vX.0.0` | Cambio de paradigma, corrección de sesgo estructural grave o nueva puerta de validación que invalida resultados previos. |
| **MINOR** | `vX.Y.0` | Nueva capacidad, módulo, ronda de ingeniería o mejora verificada con tests/métricas OOS sin invalidar la base. |
| **PATCH** | `vX.Y.Z` | Bugfix puntual, parche de seguridad o endurecimiento de contrato detectado en pruebas o verificación adversarial (`/verify`). |

---

## 3. Ficha Causal Obligatoria (4 Campos por Versión)

Toda nueva versión o descarte relevante debe quedar registrado con exactamente estos 4 campos:

```markdown
| Versión | Hito / Componente | Causa / Problema Detectado | Solución Aplicada | Evidencia Verificada | Estado |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `vX.Y.Z` | Nombre corto | Qué falló o qué cuello de botella apareció | Qué archivo, regla o motor se cambió | Tests aislados, métrica OOS, auditoría adversarial o benchmark | `EXPERIMENTAL` / `VALIDADO` / `PRODUCCIÓN` / `LEGACY / PROHIBIDO` |
```

### Reglas de Oro del Linaje Causal
1. **Separación estricta por proyecto:** Nunca mezclar el historial de un laboratorio cuantitativo con el de una app IA o un videojuego en el mismo archivo; usar 1 ledger por proyecto (`01_...`, `02_...`, `03_...`) enlazados desde un `VERSIONADO_MAESTRO.md`.
2. **Cementerio de Errores Imperdonables (Anti-Reproceso):** Todo fallo estructural grave y toda hipótesis descartada con datos reales se documenta con su causa exacta y etiqueta `⛔ LEGACY / PROHIBIDO`.
3. **Evidencia antes de Promoción:** Ninguna versión pasa a `🟢 PRODUCCIÓN` sin pasar pruebas automatizadas, verificación adversarial (`/verify`) o validación fuera de muestra (OOS).
4. **Doble capa de privacidad:** El estándar y plantillas van al repositorio público; los registros con cifras reales, cuentas o IP propietaria van solo al repositorio privado.
5. **Grafo siempre sincronizado:** Tras actualizar cualquier ledger causal, ejecutar `graphify update .` para que cualquier agente futuro consulte la evolución en segundos sin releer todo el historial.
