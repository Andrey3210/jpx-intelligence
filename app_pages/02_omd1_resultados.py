import pandas as pd
import streamlit as st

from src.jpx_app.config import RANKING, RESULTS, ROOT
from src.jpx_app.data_access.artifacts import digest, metadata, spread_path, table
from src.jpx_app.validation.ranking import ranking
from src.jpx_app.components.tables import browse_results, filters, show_table

st.write("Sharpe JPX divide la media del spread diario entre su desviación estándar. La comparación usa Momentum como referencia.")
browse_results({
    "Decisión congelada": "omd1_decision.json", "Selección principal": "omd1_seleccion_principal.csv",
    "Confirmación secundaria": "omd1_confirmacion_secundario.csv",
    "Prueba final principal": "omd1_final_principal.csv",
    "Intervalos · prueba principal": "omd1_final_bootstrap.csv",
    "Intervalos · universo secundario": "omd1_bootstrap_secundario.csv",
    "Manifiesto": "manifiesto_omd1.json",
}, ("config_id", "corte", "universo"))
