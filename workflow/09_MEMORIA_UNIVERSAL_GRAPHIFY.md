# 09. Memoria Universal Temporal con Graphify (Estándar Multi-Agente)

> **Seguridad pública:** Este documento y `tools/export_chat_timeline_graphify.py` son 100% genéricos y sanitizados. **NUNCA** subas transcripciones reales, cuentas, estrategias propietarias ni datasets privados a un repositorio público; guárdalos siempre en un repositorio **PRIVADO** dedicado (ej. `paespa-cerebro-universal`).

---

## 1. Arquitectura de Dos Capas (Público vs. Privado)

| Capa | Visibilidad | Qué contiene |
| :--- | :---: | :--- |
| **Playbook & Motor (`paespa2/paespa2`)** | **PÚBLICO** | Perfil profesional, playbooks (`workflow/00..09`), plantillas sanitizadas y el motor genérico `tools/export_chat_timeline_graphify.py`. |
| **Cerebro Universal (`paespa-cerebro-universal`)** | **PRIVADO** | Línea de tiempo completa de chats (`docs/MEMORY/TIMELINE/chats/`), grafo temporal Graphify (`graphify-out/timeline/`), pares limpios para entrenamiento local/cloud y mapa privado de proyectos/repos. |

---

## 2. Cómo ingestar cualquier chat nuevo (Costo \$0 en tokens)

```powershell
# Ingesta completa de un chat de Antigravity (redacta secretos automáticamente)
python tools\export_chat_timeline_graphify.py --chat-id <CONVERSATION_ID>

# Consulta rápida ultra-económica en tokens (rankeado de más reciente a más antiguo)
python tools\export_chat_timeline_graphify.py --query "tema o decisión" --top 5
```

### Etiquetas visuales de vigencia en la Línea de Tiempo (`graphify-out/timeline/graph.html`)
- 🟢 **ACTUAL (`<= 3 días`):** Estado vigente de decisiones y sistemas en producción.
- 🟡 **RECIENTE (`4–14 días`):** Contexto activo de iteraciones recientes.
- 🔵 **HISTÓRICO (`15–30 días`):** Referencia de rondas previas.
- ⚪ **ARCHIVO (`> 30 días`):** Contexto base o decisiones ya superadas.

---

## 3. Pasos Obligatorios al Iniciar Cualquier Proyecto Nuevo

1. **Regla de Bootstrap:** Copiar `workflow/AGENT_BOOTSTRAP_RULE.md` en `.agents/rules/` (Antigravity) y/o `CLAUDE.md` (Claude Code).
2. **Higiene de Seguridad:** Añadir `workflow/plantillas/gitignore_seguridad.txt` al `.gitignore` del proyecto (`.env`, secretos, backups locales, temporales).
3. **Memoria Viva:** Crear `docs/MEMORY/00_INDEX.md` + `CHANGELOG.md` desde el día 1.
4. **Grafo de Código (`graphify`):** Ejecutar `graphify update .` tras cambios estructurales para consultar contexto con mínimo consumo de tokens.
5. **Verificación y No-Regresión:** Ningún cambio en producción ni `git push` sin pruebas verificadas y aprobación explícita.
6. **Cierre de Sesión:** Actualizar `docs/MEMORY/TIMELINE/` con `export_chat_timeline_graphify.py` cada ~20 interacciones o al cerrar un hito importante.
