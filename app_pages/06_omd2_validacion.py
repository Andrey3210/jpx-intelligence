import pandas as pd
import streamlit as st

from src.jpx_app.config import RANKING, RESULTS, ROOT
from src.jpx_app.data_access.artifacts import digest, metadata, spread_path, table
from src.jpx_app.validation.ranking import ranking
from src.jpx_app.components.tables import browse_results, filters, show_table

st.write("La decisión congelada y el holdout posterior representan evaluaciones distintas. Consulta el criterio de cada fuente.")
browse_results({
    "Holdout 2022": "holdout_2022.csv", "Decisión congelada": "omd2_decision.json",
    "Referencia histórica": "referencia_2017_2021.csv",
    "Sensibilidad": "sensibilidad_ventana_minobs.csv",
    "Admisión principal": "omd2_admision_principal.csv",
    "Admisión secundaria": "omd2_admision_secundario.csv",
    "ARI principal": "omd2_ari_principal.csv", "ARI secundario": "omd2_ari_secundario.csv",
    "Reproducibilidad": "reproducibilidad_run1_run2.json",
}, ("universo", "etapa", "ventana", "minobs"))
with st.expander("Figuras de validación"):
    for figure in ("fig_permanencia_2022.png", "fig_transiciones_2022.png", "fig_cobertura_minobs.png"):
        image = RESULTS.parent / "evidencias" / figure
        if image.is_file():
            st.image(str(image), caption=figure)
