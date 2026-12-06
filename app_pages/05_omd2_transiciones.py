import pandas as pd
import streamlit as st

from src.jpx_app.config import RANKING, RESULTS, ROOT
from src.jpx_app.data_access.artifacts import digest, metadata, spread_path, table
from src.jpx_app.validation.ranking import ranking
from src.jpx_app.components.tables import browse_results, filters, show_table

st.write("Frecuencias y proporciones del grupo de origen al grupo de destino.")
path = RESULTS / "transiciones.csv"
frame = table(path, "desde", "hacia", "n", "proporcion")
with st.container(border=True):
    st.subheader("Cortes de comparación")
    dimensions = {
        "universo": "Universo", "etapa": "Etapa", "corte_A": "Corte inicial",
        "corte_B": "Corte final", "ventana": "Ventana", "minobs": "Mínimo de observaciones",
    }
    columns = st.columns(3)
    for index, (dimension, label) in enumerate(dimensions.items()):
        choices = sorted(frame[dimension].dropna().unique())
        selected = columns[index % 3].selectbox(label, choices)
        frame = frame[frame[dimension].eq(selected)]
if not frame.empty:
    matrix = frame.pivot(index="desde", columns="hacia", values="proporcion")
    st.caption("Matriz de proporciones por grupo de origen y destino.")
    st.dataframe(matrix.style.format("{:.1%}"), width="stretch")
show_table(frame, path)
