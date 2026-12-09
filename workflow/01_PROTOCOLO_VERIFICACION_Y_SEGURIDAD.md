# 01. Protocolo de Verificación y Seguridad Sin Fricción

## A. Filtro de 5 Puertas Antes de Instalar Cualquier Repo, Skill o MCP
Ninguna herramienta entra al entorno de trabajo sin pasar estas 5 comprobaciones en menos de 2 minutos:

1. **Utilidad real (Cero Redundancia):** ¿Resuelve un cuello de botella real que nuestras herramientas actuales NO cubren? Si duplica algo existente → **Rechazar**.
2. **Licencia y Mantenimiento:** Licencia open-source clara (`MIT`, `Apache-2.0`, `BSD`) y commits recientes.
3. **Superficie de Seguridad:**
   - ¿Pide acceso a cookies/sesiones del navegador personal, credenciales bancarias o secretos globales? → **Rechazar**.
   - ¿Ejecuta binarios opacos o descarga código remoto no auditado? → **Rechazar**.
4. **Impacto en Presupuesto de Tokens:** ¿Cuánto texto inyecta al contexto base? Si el presupuesto global de customizations supera el `40%`, no se instala nada sin podar primero algo inactivo.
5. **Reversibilidad:** Debe poder desactivarse o borrarse en 1 paso sin romper el workspace.

---

## B. Reglas Operativas Duras (Aplicables a Cualquier Agente o Terminal)
1. **Aprobación explícita antes de acciones externas:** nunca enviar postulaciones, mensajes a clientes, correos, `git push` ni aceptar contratos sin confirmación directa del usuario.
2. **Aislamiento de producción:** nunca modificar, detener ni sobrescribir sistemas en producción ni archivos activos de otra sesión paralela.
3. **Verificación post-acción obligatoria ("Done = Evidencia"):**
   - Código compilado: verificar `0 errors, 0 warnings` en log real.
   - Publicación web / formularios: verificar en el DOM que el texto, presupuesto, plazo y **cada archivo adjunto** quedaron publicados correctamente.
   - Reportes visuales: verificar captura en modo `headless=True` (nunca dejar ventanas emergentes abiertas).
4. **Higiene de navegador:** cerrar siempre el navegador automatizado (`browser_close`) inmediatamente al terminar cada tarea.
5. **Anti-bot y controles de acceso:** nunca evadir CAPTCHA, Cloudflare ni muros de autenticación; detenerse y reportar limpiamente al usuario.
6. **Protección de IP y honestidad radical:**
   - En evaluaciones con clientes, entregar únicamente compilados protegidos (solo Demo / Strategy Tester + fecha de caducidad); jamás código fuente editable antes del acuerdo y pago.
   - Cero promesas de rentabilidad futura; si un dato falta o no está verificado, declararlo explícitamente.
