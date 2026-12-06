import streamlit as st

from src.jpx_app.config import RANKING
from src.jpx_app.data_access.artifacts import metadata

st.write("Resultados congelados de JPX/Kaggle. Corte del ranking: 2022-06-24.")
st.caption("Metadatos de resultados_app/ranking_metadata.json")
st.json(metadata(RANKING.with_name("ranking_metadata.json")), expanded=False)
st.write("El informe completo está incluido en el paquete RUN_JPX del proyecto.")
st.info(
    "Explicaciones por acción y cotizaciones en vivo: sin artefactos validados disponibles."
)
