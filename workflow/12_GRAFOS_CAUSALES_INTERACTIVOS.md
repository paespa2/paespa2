# 12. Estándar de Grafos Causales Interactivos (HTML/SVG Standalone)

> **Propósito:** Visualizar linajes de versiones, dependencias entre proyectos, correlaciones en pérdidas, flujos de capital o trazas de razonamiento de agentes con claridad ejecutiva inmediata y **cero dependencias externas** (funciona 100% offline).

---

## 1. Anatomía Obligatoria del Grafo
1. **Archivo único `.html` standalone:** CSS + SVG + JavaScript embebidos (sin CDNs externos).
2. **Codificación visual consistente:**
   - **Líneas continuas:** evolución directa dentro del mismo pilar o flujo principal.
   - **Líneas punteadas:** conectores causales entre pilares (ej. un hallazgo de motor que origina una cartera o una regla de seguridad).
   - **Nodos clicables:** cada nodo muestra versión/etiqueta y estado por color (`PRODUCCIÓN` verde, `VALIDADO` azul, `PAUSADO/TRANSICIÓN` ámbar, `LEGACY/PROHIBIDO` rojo).
3. **Tarjeta de detalle inferior interactiva:** al hacer clic en cualquier nodo, actualiza la ficha con **Causa -> Solución -> Evidencia Verificada -> Estado** sin recargar la página.
4. **Selector de vistas (opcional):** cuando un ecosistema agrupa varios dominios, usar pestañas superiores para alternar entre grafos sin saturar un solo lienzo.

## 2. Casos de Uso Recomendados
- **Linaje Causal Multi-Proyecto:** evolución temporal `vMAJOR.MINOR.PATCH` y errores superados.
- **Quant Lab:** grafo de carteras y correlación SOLO en pérdidas (`<= 0.25`) + solapamiento horario.
- **Flujo de Capital / Operaciones:** rutas de financiamiento con estado y bloqueadores por nodo.
- **Agentes IA / Deep Research:** grafo de sub-queries, herramientas invocadas y fuentes citadas `[1]..[n]`.
