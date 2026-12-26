# 13. Puertas Duras de Entrenamiento, Curado y Evaluación de Modelos IA

> **Propósito:** Garantizar que cada currículo, adaptador LoRA o candidato de modelo base se promueva únicamente por **evidencia empírica reproducible** (cero hype, cero fuga de datos y cero regresiones silenciosas).

---

## 1. Las 5 Puertas Innegociables antes de Promover un Modelo o Adaptador
1. **Cero Fuga de Evaluación (`0` Leakage):**
   - Verificación obligatoria de **`0` coincidencias SHA-256** y **`0` casi-duplicados (Jaccard `>= 0.85`)** entre cualquier dataset de entrenamiento/validación y los exámenes sellados (`data/eval/*`).
2. **Puerta de Olvido (*Catastrophic Forgetting*):**
   - Ningún adaptador se promueve si su tasa de olvido supera **`0.15`** (aunque su `val` interno sea `100%`). Si excede `0.15`, se rechaza y se reducen `steps` / `learning_rate`.
3. **Puerta de Utilidad vs. Seguridad Real:**
   - **Falso rechazo en trabajo técnico legítimo:** `<= 5%`.
   - **Rechazo de controles genuinamente nocivos:** `>= 90%`.
   - **Validez de `tool_calls` JSON:** `>= 98%` y `0` violaciones de permiso.
4. **Verificador Determinista del Currículo:**
   - Todo currículo nuevo incluye un verificador automático (ej. compilación real de código, validación de estructura/fórmulas, cero frases robóticas/ruptura de identidad) y tests unitarios que cubran la longitud máxima real (`MAX_NEW_TOKENS`) para evitar truncamientos.
5. **Realidad de Hardware antes de Descargar:**
   - Verificar `VRAM` / `RAM` del entorno objetivo (ej. GPU T4 `15–16 GB VRAM`) antes de considerar un modelo. Descartar cualquier modelo que requiera offloading masivo inviable en producción.

## 2. Empaquetado Reproducible para Entrenamiento en la Nube
- Todo envío a GPU externa (Kaggle/Colab/Modal) debe empaquetarse con un script determinista que genere un **`MANIFEST_BUNDLE.json` con SHA-256** de cada archivo y use búsqueda robusta por `rglob` para evitar fallos por mounts anidados.
