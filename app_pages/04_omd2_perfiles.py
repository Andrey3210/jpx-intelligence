import pandas as pd
import streamlit as st

from src.jpx_app.config import RANKING, RESULTS, ROOT
from src.jpx_app.data_access.artifacts import digest, metadata, spread_path, table
from src.jpx_app.validation.ranking import ranking
from src.jpx_app.components.tables import browse_results, filters, show_table

st.write("Composición de los grupos y medianas de volatilidad, importe negociado y rango.")
browse_results({"Perfiles": "perfiles.csv"},
               ("universo", "etapa", "corte", "ventana", "minobs"))
