"""Exercise navigation and representative filters against the supplied artifacts."""

from pathlib import Path
import sys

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
