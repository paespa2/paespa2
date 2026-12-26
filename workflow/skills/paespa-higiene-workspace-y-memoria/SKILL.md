---
name: paespa-higiene-workspace-y-memoria
description: Estándar de higiene de carpetas (Johnny.Decimal + PARA 00_-11_), preservación de puentes en raíz, sincronización 100% de línea de tiempo de chats en Graphify y cierre obligatorio con Versionamiento Causal (vMAJOR.MINOR.PATCH). Activar al decir "organiza el proyecto", "limpia las carpetas sueltas", "actualiza la memoria universal", "cierra la sesión" o antes de abrir un chat nuevo.
---

# Skill: Higiene de Workspace, Memoria Temporal 100% y Cierre Causal

## Cuándo Activarlo
- *"organiza el proyecto"*, *"ordena las carpetas sueltas/anidadas"*, *"asegura que el chat quede en el cerebro universal"*, *"prepara el cierre de sesión"*.

## 1. Arquitectura Estándar de Carpetas (Johnny.Decimal + PARA)
Mantener la raíz del proyecto con solo los archivos esenciales de arranque (`README.md`, `00_INDICE_MAESTRO.md`, `.gitignore`, dependencias y puentes de compatibilidad activos como `engine.py`). Toda carpeta debe ir numerada:
- `00_`–`03_`: **Core, Producción, Datos Crudos Inmutables y Auditorías** *(🔒 NO MOVER sin mapa de impacto)*.
- `04_`–`05_`: **Laboratorio de Investigación Activa** (anatomía mínima `README.md`, `data/`, `src/`, `reports/`) y **Documentación/Manuales**.
- `06_`: **Histórico Legacy / Motores Obsoletos** (referencia forense, nunca mezclar con producción).
- `07_REFERENTES_EXTERNOS/`: Instaladores, `.zip` pesados, librerías o programas de referencia externa (fuera de raíz).
- `08_`–`10_`: Módulos auxiliares / portafolio / demos.
- `11_ARCHIVO_Y_EXPERIMENTOS_ANTIGUOS/`: Carpetas sin número, `scratch/`, informes viejos y scripts sueltos retirados de raíz sin romper imports activos.

## 2. Regla de Cero Rotura al Ordenar
1. Inspeccionar primero (solo lectura) antes de mover nada.
2. Nunca mover puentes de importación activos en raíz ni rutas referenciadas por producción.
3. Tras mover, ejecutar un smoke test real de importación/ejecución y actualizar `00_INDICE_MAESTRO.md`.

## 3. Ritual Obligatorio de Cierre de Sesión (5 Pasos)
1. **Línea de tiempo 100%:** Ejecutar `export_chat_timeline_graphify.py` desde el repo privado de memoria universal para capturar hasta el turno más reciente (markdown diario + pares JSONL + grafo temporal).
2. **Versionamiento Causal (`paespa-versionado-causal`):** Registrar cualquier cambio relevante con `vMAJOR.MINOR.PATCH` + *Causa -> Solución -> Evidencia Verificada -> Estado* en el ledger separado del proyecto y actualizar `VERSIONADO_MAESTRO.md`.
3. **Grafo de código:** Ejecutar `graphify update .` tras modificar código.
4. **Privacidad en 2 capas:** Datos, cuentas, montos, historiales y tableros solo en el repo privado; estándares y skills sanitizados (`0 LEAKS`) en el repo público.
5. **Confirmación explícita:** Nunca ejecutar `git push` ni despliegues sin luz verde explícita del usuario.
