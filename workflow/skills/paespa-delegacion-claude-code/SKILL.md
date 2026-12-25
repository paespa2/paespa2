---
name: paespa-delegacion-claude-code
description: Protocolo profesional de delegación a Claude Code basado en las 12 reglas de Boris Cherny (Objetivo Qué + Criterio numérico + Qué NO tocar + copia aislada + verificación adversarial /verify + 3 archivos de principios). Activar cuando Pablo diga "delega a claude code", "esto me respondió claude", "prepara el siguiente prompt para claude" o "exprimamos la suscripción de claude".
---

# Skill: Delegación Profesional a Claude Code (Estándar Boris Cherny)

## Cuándo Activarlo (Lenguaje Natural del Usuario)
- *"delega a claude code"*, *"esto me respondió claude"*, *"qué le delegamos ahora a claude"*, *"exprimamos los tokens/suscripción de claude"*.

## Reglas de Diseño del Prompt (Cero *Hobbling*)
1. **Dar el QUÉ, NO una receta rígida paso a paso:**
   - **Objetivo concreto** (qué capacidad o archivo nuevo debe existir).
   - **Criterio numérico de terminado** (ej. `0` fallos en copia aislada, latencia `< 2s`, cobertura de casos límite).
   - **Restricciones duras ("Qué NO tocar"):** SIEMPRE prohibir `deploy` y `git push` automáticos, prohibir secretos literales, prohibir modificar archivos fuera del repo.
2. **Verificación Adversarial Obligatoria (`/verify`):**
   - Exigir explícitamente intentar romper lo construido (JSON malformado, rutas fuera del workspace, nombres reservados de Windows `CON`/`NUL`, escapes de sandbox, dominios fuera de alcance) y reportar exactamente qué probó y qué vio.
3. **Principios antes que recetas:**
   - Mantener vivos los 3 documentos de principios (`PRODUCT.md`, `DESIGN.md`, `SECURITY.md`) de máximo 1 página cada uno.
4. **Cierre de ronda:**
   - Exigir respaldo previo en `history/` + actualización de `CHANGELOG.md` y `docs/MEMORY/00_INDEX.md`.
   - Al recibir la respuesta de Claude Code: auditar limitaciones reportadas y convertirlas en los objetivos prioritarios de la siguiente ronda.
