import pandas as pd
import streamlit as st

from src.jpx_app.config import RANKING, RESULTS, ROOT
from src.jpx_app.data_access.artifacts import digest, metadata, spread_path, table
from src.jpx_app.validation.ranking import ranking
from src.jpx_app.components.tables import browse_results, filters, show_table

frame = ranking()
st.caption("24 de junio de 2022 · NEU_TAIL · universo principal · puesto 1 = mejor score")
st.code(digest(RANKING, RANKING.stat().st_mtime_ns), language=None)
query = st.text_input("Buscar por código o nombre").strip()
lower, upper = st.slider("Rango de puestos", 1, len(frame), (1, len(frame)))
frame = filters(frame, ("sector",))
frame = frame[frame["ranking"].between(lower, upper)]
if query:
    match = frame["codigo"].str.contains(query, regex=False, na=False)
    match |= frame["nombre"].str.contains(query, case=False, regex=False, na=False)
    frame = frame[match]
show_table(frame, RANKING)
if not frame.empty:
    labels = frame.set_index("codigo")["nombre"].to_dict()
    code = st.selectbox("Detalle por acción", list(labels), index=None,
                        format_func=lambda key: f"{key} · {labels[key]}")
    if code is not None:
        detail = frame.loc[frame["codigo"].eq(code)].T
        detail.columns = ["Valor"]
        st.table(detail.astype(str))
