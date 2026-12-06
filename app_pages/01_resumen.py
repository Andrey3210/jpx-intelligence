import pandas as pd
import streamlit as st

from src.jpx_app.config import RANKING, RESULTS, ROOT
from src.jpx_app.data_access.artifacts import digest, metadata, spread_path, table
from src.jpx_app.validation.ranking import ranking
from src.jpx_app.components.tables import browse_results, filters, show_table

st.write("Explora el ranking de acciones japonesas y la evolución de sus perfiles de liquidez y volatilidad.")
omd1 = metadata(RESULTS / "omd1_decision.json")
omd2 = metadata(RESULTS / "omd2_decision.json")
left, middle, right = st.columns(3)
left.metric("OMD1 · confirmación", "Cumple" if omd1["cumple_meta"] else "No cumple")
middle.metric("OMD2 · decisión congelada", "Cumple" if omd2["cumple_meta"] else "No cumple")
right.metric("Ranking · 24/06/2022", f"{len(ranking()):,} acciones")
st.caption("Fuentes: decisiones congeladas de OMD1 y OMD2 y ranking validado del paquete RUN_JPX.")
st.write("Consulta OMD2 · Validación para ver los resultados de la evaluación posterior de 2021–2022.")
