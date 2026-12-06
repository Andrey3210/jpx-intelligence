# Local implementation audit

The downloaded RUN_JPX archive matched its published SHA-256.
Python 3.11.9 and the pinned research dependencies are installed in this project.
Environment and import checks passed. The baseline manifest check reported all
305 registered files intact, and the ranking validator reported zero failures.
The package audit records the original OMD1 and OMD2 runs. The app uses the
packaged results. Navigation, search, security detail, empty results and the
secondary confirmation spread view passed Streamlit smoke tests.

The extracted tree includes processed and sealed data under 01. PARCIAL,
research code and runs under P4–P9, frozen CSV/JSON under
04_RESULTADOS_FINALES/resultados, figures under evidencias, documentation,
verification scripts and resultados_app. HASHES.json records source integrity.

The ranking CSV contains fecha, codigo, nombre, sector, score, percentil,
ranking, universo and config_id. Its snapshot is 2022-06-24, NEU_TAIL, 1,991
securities in the principal universe. CSV SHA-256:
4dd49b3d84ff12c4927516184fb696a0bfa5bd21f466eced8ef80628cc6c7e35.
Daily spread columns are Date, spread, config_id, corte and universo.
Profiles are group summaries; transitions contain desde, hacia, n and proporcion.

The app can provide all historical views from these outputs. The frozen OMD2
decision is false under the earlier rule, while the later holdout has separate
metrics. Raw data, sealed labels, training, live prices and per-security SHAP
are outside the app's data access.

## Acceptance follow-up

Verified with Python 3.11.9 and Streamlit 1.68.0. The application tests cover
all eight views, the V1/V2 comparison, transition proportions for each
universe, combined ranking filters and a missing source directory.
Run `python e2e/smoke.py` to regenerate the CSV evidence, schema inventory
and JSON summary under `outputs/e2e/`. These CSVs are serialized from the
displayed tables by the test. Browser download bytes are a separate check.

After the suite, the RUN_JPX manifest showed 305 registered files, zero
missing, changed or new. Full model retraining was not part of this run.
