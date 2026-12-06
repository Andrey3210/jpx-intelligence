"""Exercise navigation and representative filters against the supplied artifacts."""

import json
import sys
from pathlib import Path
from unittest.mock import patch

import pandas as pd
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app.py"
sys.path.insert(0, str(APP.parent))
test = AppTest.from_file(str(APP), default_timeout=30).run()
for page in test.sidebar.radio[0].options:
    test.sidebar.radio[0].set_value(page).run()
    assert not test.exception, (page, test.exception)
    assert not test.error, (page, test.error)
    print(f"OK: {page}")

test.sidebar.radio[0].set_value("Ranking por acción").run()
test.text_input[0].set_value("6472").run()
assert test.dataframe[0].value["codigo"].tolist() == ["6472"]
test.selectbox[0].select("6472").run()
assert test.table
test.text_input[0].set_value("sin coincidencias").run()
assert test.info and not test.error

test.sidebar.radio[0].set_value("OMD1 · Spreads diarios").run()
test.selectbox[0].select("Confirmación secundaria").run()
assert not test.exception and not test.error
assert test.dataframe
print("OK: búsqueda, ficha, estado vacío y confirmación secundaria")

output = APP.parent / "outputs" / "e2e"
output.mkdir(parents=True, exist_ok=True)
test.sidebar.radio[0].set_value("OMD1 · Resultados").run()
test.selectbox[1].select("V1").run()
first = test.dataframe[0].value
test.selectbox[1].select("V2").run()
second = test.dataframe[0].value
assert "Sharpe_V1" in first and "Sharpe_V2" in second
assert not first["Sharpe_V1"].equals(second["Sharpe_V2"])
assert any("Corte V2" in item.value for item in test.caption)
second.to_csv(output / "omd1_corte_v2.csv", index=False)

test.sidebar.radio[0].set_value("OMD2 · Transiciones").run()
for universe in ("principal", "secundario"):
    test.selectbox[0].select(universe).run()
    transitions = test.dataframe[1].value
    assert set(transitions["universo"]) == {universe}
    assert transitions.groupby("desde")["proporcion"].sum().sub(1).abs().lt(1e-8).all()
    transitions.to_csv(output / f"omd2_transiciones_{universe}.csv", index=False)

test.sidebar.radio[0].set_value("Ranking por acción").run()
test.multiselect[0].set_value(["Banks"]).run()
test.text_input[0].set_value("8393").run()
filtered = test.dataframe[0].value
source = pd.read_csv(
    APP.parent / "public_artifacts/resultados_app/ranking_por_accion.csv",
    dtype={"codigo": "string"},
)
expected = source[source["codigo"].eq("8393")].reset_index(drop=True)
assert (
    filtered[["codigo", "sector", "ranking", "score"]]
    .reset_index(drop=True)
    .equals(expected[["codigo", "sector", "ranking", "score"]])
)
filtered.to_csv(output / "ranking_banks_8393.csv", index=False)
assert not test.exception and not test.error
with patch("src.jpx_app.config.RESULTS", output / "missing-results"):
    missing = AppTest.from_file(str(APP), default_timeout=30).run()
    assert not missing.exception
    assert missing.error and "JPX_RUN_ROOT" in missing.error[0].value

fixtures = output / "invalid-fixtures"
fixtures.mkdir(exist_ok=True)
(fixtures / "omd1_decision.json").write_text("{ invalid", encoding="utf-8")
with patch("src.jpx_app.config.RESULTS", fixtures):
    malformed = AppTest.from_file(str(APP), default_timeout=30).run()
    assert not malformed.exception
    assert malformed.error and "JSON inválido" in malformed.error[0].value

(fixtures / "transiciones.csv").write_text(
    "desde,hacia,n\n1,2,no-numérico\n", encoding="utf-8"
)
with patch("src.jpx_app.config.RESULTS", fixtures):
    test.sidebar.radio[0].set_value("OMD2 · Transiciones").run()
    assert not test.exception
    assert test.error and "Columnas faltantes" in test.error[0].value

inventory = {}
for path in sorted((APP.parent / "public_artifacts").rglob("*.csv")):
    data = pd.read_csv(path, dtype={"codigo": "string"})
    inventory[path.relative_to(APP.parent).as_posix()] = {
        "rows": len(data),
        "dtypes": data.dtypes.astype(str).to_dict(),
        "nulls": data.isna().sum().to_dict(),
        "date_ranges": {
            field: [str(data[field].min()), str(data[field].max())]
            for field in ("Date", "fecha", "corte_A", "corte_B")
            if field in data and data[field].notna().all()
        },
    }
(output / "inventory.json").write_text(
    json.dumps(inventory, indent=2), encoding="utf-8"
)
(output / "summary.json").write_text(
    json.dumps(
        {
            "status": "passed",
            "scenarios": [
                "navigation",
                "ranking detail and empty state",
                "secondary spreads",
                "OMD1 V1/V2 cut",
                "OMD2 isolated transitions",
                "Banks and code 8393",
                "missing source directory",
                "malformed JSON and incomplete transition CSV",
            ],
            "csv_evidence": "Filtered UI tables serialized by the test.",
        },
        indent=2,
    ),
    encoding="utf-8",
)
print(f"OK: pruebas de cortes, universos y filtros combinados. Evidencia: {output}")
