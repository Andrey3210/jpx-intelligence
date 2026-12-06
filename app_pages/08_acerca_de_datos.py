import streamlit as st

from src.jpx_app.config import RANKING, ROOT
from src.jpx_app.data_access.artifacts import metadata, omd2_status, parquet_summary

st.write("Resultados congelados de JPX/Kaggle. Corte del ranking: 2022-06-24.")
st.info(f"OMD2: {omd2_status()['estado_corto']}.")
st.caption("Metadatos de resultados_app/ranking_metadata.json")
st.json(metadata(RANKING.with_name("ranking_metadata.json")), expanded=False)
st.write("El informe completo está incluido en el paquete RUN_JPX del proyecto.")
st.info(
    "Explicaciones por acción y cotizaciones en vivo: sin artefactos validados disponibles."
)
with st.expander("Metadatos Parquet"):
    candidates = sorted(ROOT.glob("01.*/parcial/data/processed/desarrollo.parquet"))
    if candidates:
        source = candidates[0]
        st.caption(str(source.relative_to(ROOT)))
        st.json(parquet_summary(source, source.stat().st_mtime_ns), expanded=False)
    else:
        st.caption("Disponibles al conectar el paquete completo con JPX_RUN_ROOT.")
