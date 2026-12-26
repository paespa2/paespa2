---
name: paespa-sqx-quant-lab
description: Flujo institucional propio equivalente y superior a StrategyQuant X + QuantAnalyzer 4 en 02_PORTFOLIO_CORE/ (broker_specs.json, quant_analyzer_pro.py, core_wfm_matrix.py, core_retester.py, run_custom_project.py). Activar cuando Pablo diga "audita esta estrategia", "mira si tiene edge", "compara las carteras", "corre el árbol", "revisa correlación en pérdidas" o "evalúa esta idea de trading".
---

# Skill: PAESPA-SQX Quant Lab (Auditoría Institucional 9 Años)

## Cuándo Activarlo (Lenguaje Natural del Usuario)
- *"audita esta estrategia"*, *"mira si tiene edge"*, *"compara las carteras"*, *"corre un árbol de combinaciones"*, *"revisa correlación en pérdidas / solapamiento / Monte Carlo"*.

## Módulos Propios Disponibles (`02_PORTFOLIO_CORE/`)
1. **`broker_specs.json`** — Costos reales (spread, comisión, slippage, reglas Prop Firm, UTC) para Capital.com, FundedNext, Darwinex y eToro.
2. **`quant_analyzer_pro.py` (`v6.1.0` — Paridad 100% QuantAnalyzer 4)** — Matriz `Loss-Only Correlation <= 0.25`, Correlación Multi-Horizonte (`Hourly`/`Daily`/`Weekly`/`Monthly`), `Max Concurrent Trades` + `max_simultaneous_exposure_pct`, `Stagnation` (días / `%`) + `Stability (R²)`, `Wald–Wolfowitz Z-Score / Z-Probability`, `Monte Carlo SQX (2,000 corridas)`, `Prop Firm Rolling-Start`, `Equity Control`, What-If avanzados (`sin top-3`, `ExcludeOverlappingTrades`, `MaxTradesPerDay`, `LONG vs SHORT`), `MAE/MFE`, `Alpha vs. Beta` y `PORTFOLIO_REPORT.html`.
3. **`core_wfm_matrix.py`** — Walk-Forward Matrix (`Runs × OOS%`, `WFE >= 0.50`, `>= 70%` celdas PASS) + Estabilidad de parámetros `±10%` + `WFM_REPORT.html`.
4. **`core_retester.py` + `run_custom_project.py`** — Pipelines encadenados guardando trazabilidad en `databank_sqx.sqlite`.

## Puertas de Aceptación Obligatorias (Protocolo 0 / 34 / 39)
- **Cero lookahead** (señal en cierre `t` -> ejecución en apertura `t+1`; SL antes de TP intra-barra).
- **Split estricto:** IS (`2018–2020`, `PF >= 1.10`) vs. OOS (`2021–2026`, **`PF - 0.15 >= 1.10`** tras margen de error `-0.15 PF`).
- **Descomposición Alpha vs. Beta:** Rechazar estrategias cuya ganancia provenga únicamente de un mercado unidireccional (Beta).
- **Cartera:** `Corr_Pérdidas <= 0.25` entre todos los pares, calibración al Peor Día Histórico y `0` operaciones huérfanas al migrar EAs (Magic Number exclusivo).
