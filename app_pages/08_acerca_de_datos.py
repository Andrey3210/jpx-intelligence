import pandas as pd
import streamlit as st

from src.jpx_app.config import RANKING, RESULTS, ROOT
from src.jpx_app.data_access.artifacts import digest, metadata, spread_path, table
from src.jpx_app.validation.ranking import ranking
from src.jpx_app.components.tables import browse_results, filters, show_table

st.write("Resultados congelados de JPX/Kaggle. Corte del ranking: 2022-06-24.")
st.caption("Metadatos de resultados_app/ranking_metadata.json")
st.json(metadata(RANKING.with_name("ranking_metadata.json")), expanded=False)
st.write("El informe completo está incluido en el paquete RUN_JPX del proyecto.")
st.info("Explicaciones por acción y cotizaciones en vivo: sin artefactos validados disponibles.")
