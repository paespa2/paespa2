---
name: paespa-youtube-radar-y-forks
description: Flujo de inteligencia técnica vía Playwright MCP (YouTube -> youtranscripts.com/es/transcript/<VIDEO_ID>/ -> filtrado señal vs ruido -> auditoría de seguridad/licencia Zero Blind Forks -> fork limpio en paespa2). Activar cuando Pablo diga "mira este video", "revisa YouTube", "saca la transcripción", "mira si podemos hacer fork" o "busca repositorios para...".
---

# Skill: Radar YouTube -> `youtranscripts.com` -> Auditoría Zero Blind Forks

## Cuándo Activarlo (Lenguaje Natural del Usuario)
- *"mira este video"*, *"revisa mi YouTube / suscripciones"*, *"saca la transcripción"*, *"mira si vale la pena hacer fork de este repo"*, *"busca repositorios en GitHub para..."*.

## Procedimiento Estándar (Sin Scrapers Redundantes)
1. **Recolección (Playwright MCP):**
   - Abrir `youtube.com/feed/subscriptions` (o URL directa del video) y obtener los `VIDEO_ID` de alto valor.
2. **Transcripción Limpia (Playwright MCP):**
   - Navegar a `https://www.youtranscripts.com/es/transcript/<VIDEO_ID>/`, esperar a que desaparezca `"Cargando transcripción..."` y extraer el texto completo.
   - **Regla estricta:** Llamar SIEMPRE a `browser_close` inmediatamente al terminar.
3. **Filtro Señal vs. Ruido:**
   - Si es **estrategia de trading**: extraer reglas exactas y enviarlas al skill `paespa-sqx-quant-lab` (nunca creer resultados del video sin 9 años reales + `-0.15 PF`).
   - Si es **repositorio de GitHub**: aplicar la **Puerta Zero Blind Forks** antes de recomendar un fork:
     1. Licencia permisiva (`MIT`, `Apache-2.0`, `BSD`).
     2. Inspeccionar `package.json` / `pyproject.toml` (`0` scripts `postinstall` sospechosos, `0` telemetría oculta).
     3. Encaje directo en Bloque A, B o C.
4. **Registro:** Documentar hallazgos en `paespa-cerebro-universal/docs/MEMORY/RADAR_YOUTUBE_YYYY_MM_DD.md` y solo hacer fork en `paespa2` tras aprobación explícita del usuario.
