# CODESTYLE — JPX Intelligence

## 1. Language

- Write source code, identifiers, module names, technical documentation, logs, and commit messages in English.
- Keep user-facing application text in Spanish.
- Use clear, domain-appropriate English names for variables, functions, classes, and files.
- Do not mix languages within identifiers.

## 2. Python conventions

- Target Python 3.11.9, the verified RUN_JPX environment.
- Follow PEP 8.
- Use type hints for public functions, service boundaries, and data-access functions.
- Prefer small functions with one responsibility.
- Keep Streamlit page code thin; business logic belongs in `src/`.
- Use `pathlib.Path` for filesystem paths.
- Avoid global mutable state.
- Avoid wildcard imports.
- Do not use broad `except Exception` unless the exception is logged, translated into a useful UI error, and re-raised or safely handled.
- Avoid hidden import-time work, model training, large file reads, and filesystem writes.
- Keep deterministic behavior explicit: seeds, sort order, date cutoffs, and configuration must be visible.

## 3. Architecture and RUN_JPX boundaries

- Separate UI, data access, domain logic, and application services.
- Keep RUN_JPX outside the app source tree. Resolve its root from `JPX_RUN_ROOT` or a documented relative path.
- Validate the RUN_JPX root and expected directories at startup.
- Data-access functions must validate required columns and expected types.
- Keep source paths centralized in configuration.
- `01. PARCIAL/`, `04_RESULTADOS_FINALES/`, and `resultados_app/` are strictly read-only.
- Write generated artifacts only to `outputs/` or a dedicated test-artifact directory.
- Do not move, rename, or rewrite research scripts as part of app scaffolding.
- Do not import a research pipeline script at app import time or during a Streamlit rerun.
- Do not run training inside normal Streamlit reruns.
- Do not make the app depend on the current working directory.

## 4. Data handling

- Use explicit schemas and column lists; avoid loading unnecessary columns.
- Parse dates deliberately and normalize timezone assumptions only when the source defines them.
- Preserve missing values and source semantics.
- Never silently coerce missing `Target` or price values into observed values.
- Never use `Target` as a predictor.
- Never use `AdjClose` or `CumAdj` as predictors.
- Respect the temporal availability of fundamentals and as-of joins.
- Keep the sealed final labels out of model training, feature selection, parameter selection, and score generation.
- Do not derive per-security ranking rows from daily spread summaries.
- Do not infer SHAP contributions from global feature importance.
- Every derived metric must identify its source columns, filters, and aggregation.

## 5. Ranking artifact rules

- The only supported per-security ranking source is `resultados_app/ranking_por_accion.csv`.
- Treat the artifact as read-only. Do not edit, re-sort in place, or overwrite it.
- The supported snapshot is 2022-06-24, configuration `NEU_TAIL`, 1,991 rows.
- `ranking = 1` is the best score. Do not reverse the direction.
- Do not offer arbitrary dates. Populate selectors from the artifact's actual dates.
- Do not imply that the ranking is live, current, or personalized advice.
- If a new date is generated, run `scripts/generar_ranking.py --fecha YYYY-MM-DD` out of band, store the output under `outputs/` with a versioned name, validate it, and record its hash.
- Do not retrain or regenerate the ranking during a page request.
- Preserve the metadata fields needed for provenance: date, configuration, universe, row count, and artifact hash.

## 6. Streamlit conventions

- Use page configuration consistently.
- Use reusable rendering components for KPI cards, tables, charts, status notices, and provenance.
- Give every filter a meaningful label and safe default.
- Populate filter options from actual available data, not hard-coded assumptions.
- Use caching only for immutable reads or deterministic computations; define invalidation behavior.
- Keep page reruns fast; do not repeatedly load the full development Parquet.
- Use accessible labels and sufficient contrast.
- Do not communicate status by color alone.
- Keep empty states informative and honest.
- Show the source file and applied filters beside derived tables and charts.

## 7. Comments and documentation

- Avoid comments that merely restate the code.
- Comments are allowed when they explain a non-obvious technical constraint, temporal-safety rule, legacy behavior, or reason for a workaround.
- Do not write vague comments such as “this is important” or “handle data.”
- Prefer descriptive names and short docstrings for public interfaces.
- Document assumptions, limitations, input schemas, output schemas, and side effects.
- Keep README and technical documents synchronized with the actual implementation.

## 8. Formatting and lint

- Run `ruff format .` and `ruff check .` before every commit.
- If Ruff cannot be used, document the reason and use the agreed fallback (`black` and `isort`).
- Do not commit formatting or lint errors.
- Keep imports sorted and remove unused imports.
- Do not disable lint rules broadly to hide issues.

## 9. Dependencies

- Preserve the RUN_JPX research pins unless a documented compatibility check requires a change.
- Use an app-specific dependency file such as `requirements-app.txt`.
- Pin or constrain new dependencies after verifying compatibility with Python 3.11.
- Do not add a package merely for convenience if the standard library or existing dependencies suffice.
- Document the verified environment and installation procedure.
- Do not upgrade pandas, numpy, scikit-learn, LightGBM, or pyarrow silently.

## 10. Git and commits

Use Conventional Commits with an imperative, concise description:

- `feat: add OMD1 results page`
- `fix: handle empty date filter`
- `test: verify OMD2 transition workflow`
- `docs: clarify ranking availability`
- `refactor: isolate CSV readers`
- `chore: add app dependencies`

One commit per coherent logical checkpoint. Do not create artificial commits or commit generated data, caches, credentials, local environments, or temporary artifacts.

## 11. Production-readiness

- No hard-coded machine-specific absolute paths.
- No secrets or credentials in the repository.
- No silent fallback to fabricated or stale data.
- No unhandled failure that leaves the UI looking successful.
- Log useful diagnostic context without exposing sensitive data.
- Provide actionable error messages.
- Keep source data immutable and verify hashes.
- Ensure all displayed values can be traced to a source file or a documented calculation.
- Do not publish the raw competition CSV files or the RUN_JPX ZIP in a public repository.
