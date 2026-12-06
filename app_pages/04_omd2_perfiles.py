import streamlit as st

from src.jpx_app.components.tables import browse_results

st.write(
    "Composición de los grupos y medianas de volatilidad, importe negociado y rango."
)
browse_results(
    {"Perfiles": "perfiles.csv"}, ("universo", "etapa", "corte", "ventana", "minobs")
)
