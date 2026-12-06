import pandas as pd
import streamlit as st

from src.jpx_app.config import RANKING, RESULTS, ROOT
from src.jpx_app.data_access.artifacts import digest, metadata, spread_path, table
from src.jpx_app.validation.ranking import ranking
from src.jpx_app.components.tables import browse_results, filters, show_table
from src.jpx_app.components.layout import context

frame = ranking()
context("24/06/2022", "NEU_TAIL", "Universo principal", "Puesto 1 = mejor score")
with st.container(border=True):
    st.subheader("Filtros del ranking")
    search_col, sector_col = st.columns(2)
    with search_col:
        query = st.text_input("Buscar por código o nombre", placeholder="Ej. 6472").strip()
    with sector_col:
        frame = filters(frame, ("sector",))
    lower, upper = st.slider("Rango de puestos", 1, 1991, (1, 1991))
frame = frame[frame["ranking"].between(lower, upper)]
if query:
    match = frame["codigo"].str.contains(query, regex=False, na=False)
    match |= frame["nombre"].str.contains(query, case=False, regex=False, na=False)
    frame = frame[match]
show_table(frame, RANKING)
with st.expander("Integridad del archivo"):
    st.caption("SHA-256 del CSV validado")
    st.code(digest(RANKING, RANKING.stat().st_mtime_ns), language=None)
if not frame.empty:
    labels = frame.set_index("codigo")["nombre"].to_dict()
    code = st.selectbox("Detalle por acción", list(labels), index=None,
                        format_func=lambda key: f"{key} · {labels[key]}")
    if code is not None:
        detail = frame.loc[frame["codigo"].eq(code)].T
        detail.columns = ["Valor"]
        st.table(detail.astype(str))
