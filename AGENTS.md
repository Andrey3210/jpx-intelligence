# AGENTS — Instructions for the coding agent

## Mission

Build the JPX Intelligence Streamlit application by reading and following:

1. `SPECS.md`
2. `README.md`
3. `CODESTYLE.md`
4. `ROADMAP.md`
5. `IMPLEMENTATION_AUDIT.md`
6. `RUN_JPX/README.md`
7. `RUN_JPX/AUDITORIA_RUN_JPX.md`
8. `RUN_JPX/PERFIL_ARCHIVOS.md`
9. `RUN_JPX/GUIA_PARA_EL_AGENTE.md`

RUN_JPX is the authority for project-specific facts. Do not invent metrics, ticker-level predictions, model outputs, dependencies, or business claims.

## Mandatory operating rules

- Read all required documents before changing code.
- Complete ROADMAP items in order and update the checkboxes as work is completed.
- Inspect the actual code and data schemas before designing adapters or UI.
- Reuse RUN_JPX results. Do not rebuild OMD1/OMD2 research from scratch.
- Do not claim a pipeline is executable until imports, inputs, paths, and side effects have been verified.
- Do not silently repair or rewrite the historical research logic.
- Do not modify RUN_JPX source data, results, research code, or manifests.
- Ask for missing approved source files when they are required; do not fabricate replacements.
- Keep the user-facing application in Spanish and the codebase / technical documentation in English.
- Preserve the selected visual direction C — Estilo Corporativo JPX.
- Keep `01. PARCIAL/`, `04_RESULTADOS_FINALES/`, and `resultados_app/` read-only.
- Write generated files only to `outputs/` or a dedicated E2E artifact directory.
- Never overwrite source CSV, JSON, Parquet, notebooks, or report files.
- Use only the validated ranking artifact for per-security ranking. Do not retrain inside the app.
- Do not add SHAP explanations unless they are generated from the exact fitted model and prediction instance and independently verified.
- Do not present historical analysis as current market data or personalized investment advice.

## RUN_JPX execution facts

These facts were verified before this file was updated. Re-verify them in your own environment; do not assume.

- Python 3.11.9, pandas 3.1.1, numpy 2.4.6, scikit-learn 1.9.1, LightGBM 4.7.0, pyarrow 26.0.1, scipy 1.17.1, matplotlib 3.11.2.
- `python scripts/verificar_entorno.py` passes.
- `python scripts/verificar_imports.py` passes; P6 → P7 and P9 → P8 are complete.
- `python scripts/generar_ranking.py` produces 1,991 securities at 2022-06-24 with `NEU_TAIL`.
- `python scripts/run_omd1_final.py` reproduces the baseline with maximum difference 0.0.
- `python scripts/run_omd2_validacion.py run1` reproduces five CSV outputs with maximum difference 0.0.
- A clean extraction of the delivery ZIP passed environment, import, and ranking validation; the regenerated ranking was byte-identical.

The only code change inside RUN_JPX is a route constant in `p8_omd2.py` (`parents[3]` → `parents[2]`). The original project file was restored unchanged. No calculation changed.

## Testing rules

- NEVER write unit tests after you write code.
- Highly prefer E2E tests as the sole testing mechanism.
- Use E2E tests to verify complex features work.
- At the end of E2E tests, produce a verifiable and repeatable artifact.
- If you must test a system in isolation, FIRST write all the ways it could fail, THEN write the code.
- Tautological tests are harmful.
- Change-detector tests are harmful.
- Do not create regression tests for bug fixes without a genuine gap in behavior testing.
- When writing E2E tests, do not pick the simplest possible scenario to prove it works. Pick a medium-to-hard scenario.
- E2E tests must exercise observable user behavior with real RUN_JPX data, not merely assert that a mock returns configured values.
- Failure output must identify the affected screen / workflow and relevant data context.
- Preserve test artifacts such as screenshots, exported CSVs, logs, and a machine-readable test summary under a dedicated output directory.

If an isolated component genuinely needs verification, enumerate its realistic failure modes before implementing it and prefer verifying it through a user-visible E2E flow. Do not add unit-test suites as a default.

## Git and formatting

- Use Conventional Commits: `feat:`, `fix:`, `test:`, `docs:`, `refactor:`, `chore:`.
- Make one commit per meaningful logical checkpoint.
- Before EVERY commit, run:
  - `ruff format .`
  - `ruff check .`
- If Ruff is unavailable, use `black .` and `isort .` and document the fallback.
- Do not commit with formatting or lint errors.
- Do not commit temporary files, caches, generated Parquet, local environments, or E2E artifacts unless the project explicitly requires them.
- Commit messages must be imperative and describe the actual change.
- Do not create artificial commits to inflate commit count.

## Data and research safety

- `01. PARCIAL/` and `04_RESULTADOS_FINALES/` are read-only.
- `resultados_app/` is read-only for the application.
- The sealed `prueba_final_labels.parquet` must not be used for training, feature selection, parameter selection, or ranking construction.
- `AdjClose` and `CumAdj` must not be predictors.
- Respect point-in-time availability of fundamentals.
- Do not use contemporaneous `Target` or future-date information as a predictor.
- Do not turn missing prices or labels into observed values without explicit source-protocol support.
- OMD1 daily spreads are not security-level recommendations.
- OMD2 is temporal clustering / profile analysis, not stock-return prediction.
- The source decision records OMD1 frozen candidate `NEU_TAIL` with `cumple_meta: true` under the specified rule.
- The source decision records OMD2 candidate B / KMeans / k=2 with `cumple_meta: false`.
- Keep these statuses scoped to their source evaluation protocol.

## Ranking rules

- The only supported ranking source is `resultados_app/ranking_por_accion.csv`.
- The supported snapshot is 2022-06-24, configuration `NEU_TAIL`, 1,991 rows.
- Do not derive ranks from daily spreads.
- Do not retrain, re-score, or regenerate the ranking during a Streamlit rerun.
- Do not offer arbitrary dates. Use the artifact's actual date.
- If another date is required, generate it out-of-band with the documented script, store it under `outputs/` with a versioned name, and validate it before exposing it.
- Show the historical-research warning and provenance.
- Security detail may use only artifact fields and documented safe joins.
- SHAP remains unavailable until an exact model-compatible explanation artifact is generated and verified.

## Required first action

Before implementation, review RUN_JPX and produce or update a concise `IMPLEMENTATION_AUDIT.md` with:

- actual repository tree;
- actual input and output schemas;
- dependencies and Python compatibility;
- verified OMD1/OMD2 execution status;
- ranking artifact schema, date, row count, and hash;
- which application pages can be built immediately;
- which features remain gated;
- baseline source hashes.

Do not start app implementation until the audit is complete.

## Completion report

At the end, report:

- completed ROADMAP items;
- remaining items and blockers;
- exact command to install and run the app;
- E2E scenarios executed and pass/fail status;
- paths to repeatable E2E artifacts;
- confirmation that RUN_JPX source hashes did not change;
- whether ranking / SHAP features are enabled or still gated;
- latest commit hashes and messages.

Never claim completion for an unchecked or unverified item.
