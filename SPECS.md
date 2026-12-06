# SPECS — JPX Intelligence

**Product:** JPX Intelligence
**Project:** Priorización de acciones japonesas para el boletín *Antes de abrir*
**Document status:** Implementation specification, aligned with RUN_JPX
**Language policy:** Source code, identifiers, technical documentation, and commit messages in English. User-facing application copy in Spanish.

## 1. Product objective

Build a local, interactive Streamlit application that presents the existing JPX research outputs as an analyst-facing market-intelligence tool.

The application is a presentation and analysis layer over RUN_JPX. It reads validated CSV, JSON, Parquet, and image artifacts. It does not retrain OMD1 or OMD2 during a page request, does not execute trades, and does not imply current investment recommendations.

The validated package already provides:

- OMD1 historical evaluation and daily spread evidence.
- OMD2 profiles, transitions, temporal stability, holdout, and sensitivity evidence.
- A precomputed per-security OMD1 ranking for one supported historical date.
- Processed data, raw competition inputs, metadata, hashes, and a final report.

## 2. Design direction

Use visual option **C — Estilo Corporativo JPX**.

- White / very light neutral canvas.
- JPX-inspired red as the primary accent, with dark charcoal text.
- Restrained red/green status colors; never use color alone to convey meaning.
- Professional financial-research aesthetic, not a retail trading terminal.
- Left navigation, clear page hierarchy, compact KPI cards, readable tables, restrained charts.
- Spanish user interface.
- The design is inspired by the Tokyo market context; do not imply official affiliation, endorsement, or use of protected JPX branding unless separately authorized.

The four-option concept image is a visual direction only. It is not a source of factual metrics, labels, stock codes, or business claims.

## 3. Verified project facts

RUN_JPX is the source of truth for the application. The following facts were verified before this specification was updated.

### 3.1 Runtime

- Python 3.11.9.
- pandas 3.1.1.
- numpy 2.4.6.
- scikit-learn 1.9.1.
- LightGBM 4.7.0.
- pyarrow 26.0.1.
- scipy 1.17.1.
- matplotlib 3.11.2.
- Streamlit is not part of the research environment; the app must declare it in an app-specific dependency file.

### 3.2 Package layout

Paths below are relative to the extracted `RUN_JPX/` directory.

| Purpose | Path |
|---|---|
| Quick start | `00_LEEME.md` |
| Full guide | `README.md` |
| Package audit | `AUDITORIA_RUN_JPX.md` |
| Column and null profile | `PERFIL_ARCHIVOS.md` |
| Agent handoff | `GUIA_PARA_EL_AGENTE.md` |
| Data and license notes | `LICENCIAS_Y_DATOS.md` |
| Integrity manifest | `HASHES.json` |
| Processed data | `01. PARCIAL/parcial/data/processed/` |
| Raw competition data | `01. PARCIAL/parcial/jpx-tokyo-stock-exchange-prediction/` |
| P6 code and results | `09. MEJORA DE OBJETIVOS – P6/` |
| P7 code and results | `10. ITERACIÓN V3 – P7/` |
| P8 code and results | `11. ITERACIÓN V4 – P8/` |
| P9 code and results | `12. VALIDACIÓN V5 – P9/` |
| Curated final results | `04_RESULTADOS_FINALES/resultados/` |
| Curated evidence figures | `04_RESULTADOS_FINALES/evidencias/` |
| Ranking artifact | `resultados_app/ranking_por_accion.csv` |
| Ranking metadata | `resultados_app/ranking_metadata.json` |
| Data dictionary | `00_DOCUMENTOS/diccionario_salida.md` |
| Final report | `00_DOCUMENTOS/Informe_Final_JPX.pdf` |
| Verification scripts | `scripts/` |
| Execution logs | `logs/` |
| Validation checks | `validacion/` |

Processed files:

- `desarrollo.parquet`
- `prueba_final_features.parquet`
- `prueba_final_labels.parquet` (sealed; evaluation only)
- `financials_limpio.parquet`
- `stock_list_limpio.parquet`
- `particiones.parquet`
- `hashes.json`
- `diccionario_salida.md`

### 3.3 Execution status

The package is self-contained and was executed end to end in this environment.

| Command | Verified result |
|---|---|
| `python scripts/verificar_entorno.py` | Environment and required files complete |
| `python scripts/verificar_imports.py` | P6 → P7 and P9 → P8 import chains complete |
| `python scripts/generar_ranking.py` | 1,991 securities at 2022-06-24, configuration `NEU_TAIL` |
| `python scripts/validar_ranking.py` | Unique codes, contiguous ranks 1–1,991, finite scores, 33 sectors |
| `python scripts/run_omd1_final.py` | Reproduced baseline with maximum difference 0.0 |
| `python scripts/run_omd2_validacion.py run1` | Five CSV outputs with maximum difference 0.0; internal reproducibility 0.0 |

A clean extraction of the delivery ZIP passed environment, import, and ranking validation. The ranking regenerated from that clean extraction was byte-identical to the packaged artifact.

### 3.4 Ranking artifact

`resultados_app/ranking_por_accion.csv` is the only supported per-security ranking source.

Columns:

| Column | Meaning |
|---|---|
| `fecha` | Historical evaluation date; currently `2022-06-24` |
| `codigo` | JPX securities code |
| `nombre` | Security name from `stock_list.csv` |
| `sector` | 33-sector classification |
| `score` | `NEU_TAIL` score; higher is better |
| `percentil` | Score percentile within the date |
| `ranking` | 1 = best score |
| `universo` | `principal` |
| `config_id` | `NEU_TAIL` |

The artifact has 1,991 rows, 33 sectors, no null codes or names, and contiguous ranks.

`resultados_app/ranking_metadata.json` records the training cutoff, purge, model parameters, versions, source hashes, and the historical-research warning.

### 3.5 Frozen decisions

- OMD1 frozen candidate: `NEU_TAIL`, with `cumple_meta: true` under the project's stated decision rule.
- OMD2 candidate: B / KMeans / k=2, with `cumple_meta: false`.
- OMD2 is a temporal grouping and profile analysis, not a stock-return predictor.
- The ranking is a historical research output, not a live recommendation.

### 3.6 Integration boundaries

- OMD1 and OMD2 dependencies are present in RUN_JPX. The previous missing P6/P8 modules are resolved.
- One route constant in `p8_omd2.py` was adjusted inside the package (`parents[3]` → `parents[2]`) so P8 resolves `01. PARCIAL` inside RUN_JPX. The original project file was restored unchanged. No research calculation changed.
- The app must not import research pipeline scripts at runtime. It reads result files.
- The app must not retrain models during a page request or a Streamlit rerun.
- The ranking artifact is a single-date snapshot. Do not offer a free-form date selector. If additional dates are generated, they must be produced out of band and recorded as versioned artifacts.
- No serialized model, no SHAP artifact, and no live market feed are included.
- Raw competition CSV files are included for reproducibility but must not be redistributed publicly.

## 4. Users and primary workflow

**Primary user:** an analyst preparing the historical/weekly review for the *Antes de abrir* bulletin.

Primary workflow:

1. Open the overview.
2. Review OMD1 and OMD2 status and evidence.
3. Inspect OMD1 metrics and daily spreads by supported window and configuration.
4. Inspect OMD2 profiles, transitions, and validation.
5. Open the ranking for the supported historical date and filter by sector or code.
6. Export a table or report without modifying source data.

Selectors must be populated from dates, windows, configurations, and sectors actually present in the files.

## 5. Functional requirements

### FR-01 — Overview

Show:

- Project title and concise purpose.
- Supported evaluation period and ranking date.
- Separate OMD1 and OMD2 status summaries.
- Ranking artifact status and coverage.
- Navigation to detailed pages.
- Data provenance and historical-research notice.

Do not combine OMD1 and OMD2 into a single score. They measure different things.

### FR-02 — OMD1 results

Read and present:

- `04_RESULTADOS_FINALES/resultados/omd1_decision.json`
- `04_RESULTADOS_FINALES/resultados/omd1_seleccion_principal.csv`
- `04_RESULTADOS_FINALES/resultados/omd1_confirmacion_secundario.csv`
- `04_RESULTADOS_FINALES/resultados/omd1_final_principal.csv`
- `04_RESULTADOS_FINALES/resultados/omd1_final_bootstrap.csv`
- `04_RESULTADOS_FINALES/resultados/omd1_bootstrap_secundario.csv`
- `04_RESULTADOS_FINALES/resultados/manifiesto_omd1.json`

Display metric definitions and the exact universe, period, and evaluation context beside values. Use the frozen candidate recorded in the decision and manifests. Do not select a new winner in the UI.

The decision file identifies `NEU_TAIL` as the frozen candidate and records `cumple_meta: true` under the stated rule. Preserve that scope. It is not a guarantee of future performance.

### FR-03 — OMD2 results

Read and present:

- `04_RESULTADOS_FINALES/resultados/omd2_decision.json`
- `04_RESULTADOS_FINALES/resultados/omd2_admision_principal.csv`
- `04_RESULTADOS_FINALES/resultados/omd2_admision_secundario.csv`
- `04_RESULTADOS_FINALES/resultados/omd2_ari_principal.csv`
- `04_RESULTADOS_FINALES/resultados/omd2_ari_secundario.csv`
- `04_RESULTADOS_FINALES/resultados/perfiles.csv`
- `04_RESULTADOS_FINALES/resultados/transiciones.csv`
- `04_RESULTADOS_FINALES/resultados/referencia_2017_2021.csv`
- `04_RESULTADOS_FINALES/resultados/holdout_2022.csv`
- `04_RESULTADOS_FINALES/resultados/sensibilidad_ventana_minobs.csv`
- `04_RESULTADOS_FINALES/resultados/reproducibilidad_run*.json`
- Figures in `04_RESULTADOS_FINALES/evidencias/`

The decision file identifies candidate B / KMeans / k=2 and records `cumple_meta: false`. Present this accurately. Do not re-label OMD2 as a stock-price predictor.

### FR-04 — OMD1 daily spread explorer

Read the daily spread files from:

- `10. ITERACIÓN V3 – P7/ejecuciones/omd1_seleccion_run1/spreads.csv`
- `10. ITERACIÓN V3 – P7/ejecuciones/omd1_confirmacion_run1/spreads.csv`

Verified columns: `Date`, `spread`, `config_id`, `corte`, `universo`.

Required filters, only when supported by the data:

- execution stage,
- `config_id`,
- `corte`,
- `universo`,
- date range within the file's actual dates.

Display:

- daily spread series,
- summary metrics derived transparently from selected rows,
- row count and available date range,
- source file and applied filters.

Do not call a daily spread a per-stock return or a per-stock recommendation.

### FR-05 — OMD2 profiles and transitions

Allow the user to:

- filter by `universo`, `etapa`, `corte`, `ventana`, and `minobs` where those columns exist;
- inspect profile size, percentage, median volatility, median traded amount, and median range;
- inspect transition counts and proportions (`desde` → `hacia`);
- compare historical and holdout outputs without merging incompatible configurations.

Identify whether a value belongs to historical reference, holdout, or sensitivity analysis.

### FR-06 — Per-security OMD1 ranking

This feature is available from `resultados_app/ranking_por_accion.csv`.

Requirements:

1. Read the packaged artifact; do not retrain inside the app.
2. Show the supported date from the artifact. Do not offer arbitrary dates.
3. Provide filters populated from actual data: sector, code/name search, rank range.
4. Display code, name, sector, score, percentile, rank, date, universe, and configuration.
5. Display provenance: artifact path, row count, date, configuration, and artifact hash.
6. Make clear that the ranking is historical research, not a recommendation.
7. Keep the ranking table read-only.
8. If a new date is needed, generate it out of band with `python scripts/generar_ranking.py --fecha YYYY-MM-DD`, store it as a versioned artifact, and validate it before exposing it.

Prohibited:

- deriving per-security ranks from daily spread aggregates;
- inventing scores, tickers, sectors, or ranks;
- using `prueba_final_labels.parquet` to construct or adjust the ranking;
- presenting the ranking as live or personalized advice;
- retraining during a Streamlit rerun.

### FR-07 — Security detail

Enable a security detail view using only fields present in the ranking artifact and safe joins:

- code,
- name,
- sector,
- score,
- percentile,
- rank,
- evaluation date,
- universe,
- configuration.

Do not add price, market capitalization, or fundamentals unless the source file and its point-in-time semantics are documented. Do not add SHAP or feature-level explanations unless an exact model-compatible explanation artifact exists and is validated.

### FR-08 — Export

Allow CSV export of the currently displayed, filtered source rows or validated ranking rows. Include a clear filename and provenance note. Export must not overwrite project inputs or results.

### FR-09 — Data and provenance status

Show:

- data source filenames,
- data version or hash where available,
- selected filters,
- evaluation period and ranking date,
- whether values are source results or app-derived summaries,
- warnings when a feature is unavailable or a result is exploratory.

## 6. Data integrity and research safeguards

These are non-negotiable:

- `01. PARCIAL/` and `04_RESULTADOS_FINALES/` are read-only.
- `resultados_app/` is read-only for the application.
- App-generated files go to `outputs/` or remain in memory.
- Never overwrite source CSV, JSON, Parquet, notebook, or report files.
- Preserve `HASHES.json` and verify source hashes when feasible.
- Use `00_DOCUMENTOS/diccionario_salida.md` as the authority for processed data semantics.
- `AdjClose` and `CumAdj` are not predictors.
- Do not use contemporaneous `Target` as a predictor.
- Do not use future-date columns or future disclosures.
- Respect `fecha_disponible` and as-of joins for fundamentals.
- Do not use `prueba_final_labels.parquet` for training, feature engineering, variable selection, model selection, or hyperparameter tuning.
- Preserve the temporal split and sealed holdout meaning.
- Do not impute missing trading prices or silently turn missing labels into observed values.
- Distinguish actual source metrics from app-derived descriptive calculations.
- Do not present academic historical findings as current investment advice.

## 7. Non-functional requirements

- Python 3.11.
- Streamlit UI.
- Fast page loads: cache immutable file reads.
- Do not load `desarrollo.parquet` (182 MB, 2.33 million rows) on every rerun.
- Use explicit, typed data-access functions and schema validation.
- Graceful handling of missing files, columns, empty filters, invalid dates, and malformed JSON.
- No hidden network dependency; the app must work locally with RUN_JPX.
- Keep UI responsive at typical laptop sizes.
- Accessibility: readable contrast, labels, keyboard-operable controls, non-color-only statuses.
- Spanish UI, English codebase.

## 8. Information architecture

1. **Resumen** — project context, data status, OMD1/OMD2 headline status, ranking snapshot status.
2. **OMD1 · Resultados** — frozen candidate, windows, Sharpe/spread/IC, bootstrap.
3. **OMD1 · Spreads diarios** — filters and time series.
4. **OMD2 · Perfiles** — profiles by supported period and universe.
5. **OMD2 · Transiciones** — transition matrices and proportions.
6. **OMD2 · Validación** — ARI, silhouette, coverage, holdout, sensitivity, reproducibility.
7. **Ranking por acción** — available from the validated snapshot.
8. **Acerca de / Datos** — methodology, provenance, definitions, limitations.

The agent may consolidate pages if usability improves, but must preserve all functional distinctions and safeguards.

## 9. Proposed repository structure

Keep RUN_JPX as an immutable data and research source. Create the app in a separate directory:

```text
jpx-intelligence/
├── app.py
├── app_pages/
│   ├── 01_resumen.py
│   ├── 02_omd1_resultados.py
│   ├── 03_omd1_spreads.py
│   ├── 04_omd2_perfiles.py
│   ├── 05_omd2_transiciones.py
│   ├── 06_omd2_validacion.py
│   └── 07_ranking_accion.py
├── src/
│   └── jpx_app/
│       ├── config.py
│       ├── data_access/
│       ├── domain/
│       ├── services/
│       ├── components/
│       └── validation/
├── assets/
├── outputs/
├── e2e/
├── requirements-app.txt
├── README.md
├── SPECS.md
├── ROADMAP.md
├── CODESTYLE.md
├── AGENTS.md
└── IMPLEMENTATION_AUDIT.md
```

`config.py` must resolve the RUN_JPX root from an environment variable such as `JPX_RUN_ROOT` or a documented relative path. It must validate the expected directories at startup.

## 10. Acceptance criteria

The MVP is complete when:

- The Streamlit app starts locally using documented commands.
- Every page uses actual RUN_JPX data and displays provenance.
- OMD1 frozen candidate and decision status are displayed correctly.
- OMD2 candidate and failed meta status are displayed correctly.
- OMD1 daily spreads can be filtered and plotted without calling them security-level predictions.
- OMD2 profiles, transitions, and validation outputs can be inspected with compatible filters.
- The ranking page reads the validated artifact, shows 1,991 rows for 2022-06-24, filters by sector and search, and exports without modifying sources.
- Missing or unsupported data is explained instead of fabricated.
- Source directories remain unchanged and their hashes remain valid.
- CSV exports work and are written outside source directories.
- Key E2E workflows pass with real package files and produce repeatable artifacts.
- README instructions reproduce setup and launch.
- No unverified ranking, SHAP explanation, or live market claim is shown.

## 11. Out of scope

- Brokerage, order placement, or portfolio management.
- Live market data or live investment recommendations.
- Retraining or redesigning OMD1/OMD2 as a new research project inside the app.
- Replacing the official target or changing temporal validation.
- Editing source datasets or historical result files.
- Claiming that OMD2 predicts stock returns.
- Fabricated stock-level data, company facts, SHAP contributions, or performance metrics.
