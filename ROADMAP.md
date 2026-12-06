# ROADMAP — JPX Intelligence

**Execution rule:** complete tasks in order unless a dependency requires a documented adjustment. Update checkboxes as work is completed. Every milestone must leave the repository runnable or in a clearly documented state.

Verified starting point: RUN_JPX passed environment, import, ranking, OMD1, and OMD2 checks. The app itself does not exist yet.

## Phase 0 — Audit RUN_JPX and establish the baseline

- [ ] Read `SPECS.md`, `README.md`, `CODESTYLE.md`, `AGENTS.md`, `IMPLEMENTATION_AUDIT.md`, `RUN_JPX/README.md`, `RUN_JPX/AUDITORIA_RUN_JPX.md`, `RUN_JPX/PERFIL_ARCHIVOS.md`, and `RUN_JPX/GUIA_PARA_EL_AGENTE.md`.
- [x] Run `python scripts/verificar_entorno.py` and `python scripts/verificar_imports.py` inside RUN_JPX.
- [ ] Inventory every file and inspect the schemas of every CSV/JSON/Parquet file the app will read.
- [ ] Confirm the ranking artifact schema, row count, date, configuration, and metadata hash.
- [ ] Inspect OMD1 and OMD2 scripts for import-time side effects, hard-coded paths, and output writes.
- [ ] Confirm that OMD1/OMD2 dependencies are present and that no research script needs to be modified.
- [ ] Record baseline SHA-256 hashes for `01. PARCIAL/`, `04_RESULTADOS_FINALES/`, and `resultados_app/`; verify against `RUN_JPX/HASHES.json`.
- [ ] Create or update `IMPLEMENTATION_AUDIT.md` with actual schemas, supported pages, and remaining app blockers.

**Exit criteria:** exact source inventory, schema map, dependency map, ranking provenance, and baseline hashes are documented. No app code has modified RUN_JPX.

## Phase 1 — App foundation and design system

- [ ] Create the Streamlit app structure in a separate directory.
- [ ] Add the app-specific dependency file without changing the research environment.
- [ ] Implement shared configuration for the RUN_JPX root, page metadata, theme, and read-only source directories.
- [x] Implement the corporate JPX design direction C: white/light surfaces, JPX-inspired red accent, charcoal text, restrained status colors.
- [ ] Create reusable sidebar/navigation, page header, KPI card, table, chart, warning, and provenance components.
- [ ] Keep the UI in Spanish and source code / technical documentation in English.
- [ ] Add a persistent academic-prototype / historical-data disclaimer.
- [ ] Verify that the app starts with a minimal overview before adding advanced features.

**Exit criteria:** app launches; navigation and visual system are consistent; no research data is modified.

## Phase 2 — Safe data-access layer

- [ ] Implement explicit readers for required CSV and JSON outputs.
- [ ] Implement schema checks for required columns and types.
- [ ] Implement selective Parquet metadata reads; do not eagerly load `desarrollo.parquet` on every rerun.
- [ ] Add caching for immutable reads with keys that account for source path, modification state, or content hash.
- [ ] Validate expected categories and filter values from the actual files.
- [ ] Handle missing, empty, malformed, or incompatible files with actionable UI errors.
- [ ] Keep all writes restricted to `outputs/` or in-memory data.
- [ ] Verify baseline source hashes remain unchanged.

**Exit criteria:** every required result file can be loaded through a single documented data-access layer.

## Phase 3 — MVP: OMD1 historical results

- [ ] Build the OMD1 results page from the decision JSON, manifests, and CSVs in `04_RESULTADOS_FINALES/resultados/`.
- [ ] Show the frozen candidate exactly as recorded in source files.
- [ ] Show selection / confirmation / final evaluation separately; do not mix universes or periods.
- [ ] Display Sharpe, spread, IC, coverage, daily count, bootstrap interval, and other metrics only when present in the relevant source.
- [ ] Add metric definitions and evaluation context.
- [ ] Build the daily spread explorer from the P7 execution spreads files.
- [ ] Add filters for columns that actually exist: `config_id`, `corte`, `universo`, and date range.
- [ ] Ensure the plot label says “spread diario” and not per-security return or stock recommendation.
- [ ] Add filtered CSV export to `outputs/`.

**Exit criteria:** OMD1 results and daily spreads can be explored using only actual saved source outputs.

## Phase 4 — MVP: OMD2 profiles, transitions, and validation

- [x] Build the profile explorer from `perfiles.csv`.
- [x] Build the transition explorer from `transiciones.csv`.
- [x] Build the validation page from admission, ARI, reference, holdout, sensitivity, decision, and reproducibility files.
- [ ] Distinguish `principal` from `secundario`, historical reference from holdout, and sensitivity configurations.
- [ ] Display OMD2 candidate B / KMeans / k=2 and `cumple_meta: false` exactly as recorded in `omd2_decision.json`.
- [ ] Explain that OMD2 is a temporal grouping/profile analysis, not a return predictor.
- [ ] Add figure previews where the evidence files are relevant.
- [ ] Add CSV export to `outputs/`.

**Exit criteria:** OMD2 metrics, profiles, and transitions can be inspected without conflating incompatible configurations.

## Phase 5 — Ranking por acción from the validated artifact

The ranking is no longer blocked. RUN_JPX includes a validated artifact.

- [ ] Read `resultados_app/ranking_por_accion.csv` and `resultados_app/ranking_metadata.json`.
- [ ] Verify the schema and integrity: 1,991 rows, date 2022-06-24, configuration `NEU_TAIL`, unique codes, contiguous ranks, finite scores, 33 sectors.
- [ ] Display the supported date and provenance beside the table.
- [ ] Add filters populated from actual data: sector, code/name search, rank range.
- [ ] Display code, name, sector, score, percentile, rank, universe, and configuration.
- [ ] Make clear that the ranking is historical research, not a recommendation.
- [ ] Export the filtered ranking to `outputs/`.
- [ ] Do not retrain inside the app, derive ranks from spreads, or offer arbitrary dates.
- [ ] If another date is required, generate it out-of-band with `python scripts/generar_ranking.py --fecha YYYY-MM-DD`, store it as a versioned artifact, and validate it before exposing it.

**Exit criteria:** the ranking page reads and filters the validated artifact, exports correctly, and preserves provenance. No research script runs during a request.

## Phase 6 — Security detail and explainability

- [ ] Enable a security detail view using only artifact fields and documented safe joins.
- [ ] Show code, name, sector, score, percentile, rank, date, universe, and configuration.
- [ ] Do not add price, market capitalization, or fundamentals unless the source and point-in-time semantics are documented.
- [ ] Investigate model-specific explanation support before adding SHAP.
- [ ] If valid SHAP is unavailable, do not substitute global importance, invented contributions, or unrelated explanation plots.
- [ ] Label any explanation with its model, date, input feature set, and method.
- [ ] Verify explanation values against the exact prediction instance.

**Exit criteria:** security-level information is grounded in the validated artifact, or the feature remains disabled with a clear explanation.

## Phase 7 — E2E verification, hardening, and release

- [ ] Before implementation of each critical workflow, enumerate realistic failure modes and expected observable behavior.
- [ ] Write E2E scenarios for medium-to-hard user journeys using real RUN_JPX data.
- [ ] Cover app launch, filters, cross-page navigation, OMD1 exploration, OMD2 exploration, ranking filters and export, and error states.
- [ ] Ensure each E2E test can fail when real behavior is broken; avoid tautological or mock-only assertions.
- [ ] Produce repeatable artifacts: screenshots, exported CSVs, logs, and a machine-readable test summary under a dedicated test-output folder.
- [ ] Test empty filters, missing files, malformed inputs, unsupported dates, and large-file behavior.
- [ ] Run formatting and lint checks before every commit.
- [ ] Verify source hashes after the complete E2E run.
- [ ] Finalize README setup, launch, data provenance, limitations, and troubleshooting.
- [ ] Ensure no unresolved blocker is hidden behind a successful-looking UI state.

**Exit criteria:** documented local setup, repeatable E2E evidence, unchanged source data, and an honest feature-availability status.

## Required E2E scenarios

1. App launch and overview: OMD1 `NEU_TAIL`, OMD2 `cumple_meta: false`, ranking date 2022-06-24.
2. OMD1 window filter: changing `corte` changes the displayed metrics and the source context label.
3. OMD1 spread explorer: filter by `config_id` and date range; export; verify row count.
4. OMD2 holdout: transition proportions sum to 1 per source group; principal and secondary are not mixed.
5. Ranking: filter sector `Banks`, search a known code, verify rank and score, export the filtered CSV.
6. Error state: point the app to a test copy with a missing result file; verify an actionable message, not a blank page or fabricated data.
7. Integrity: run the source hash check after the E2E suite; confirm no source file changed.

## Commit checkpoints

Use Conventional Commits. Make one commit per coherent milestone or logical change:

- `docs: align app specification with RUN_JPX`
- `chore: scaffold Streamlit application`
- `feat: add validated RUN_JPX data access`
- `feat: add OMD1 historical results dashboard`
- `feat: add OMD2 profile and validation views`
- `feat: add validated OMD1 ranking view`
- `test: verify critical analyst workflows end to end`
- `docs: finalize application setup and limitations`

Do not create empty or artificial commits merely to increase the count. Each commit must represent a meaningful, formatted, lint-clean checkpoint.
