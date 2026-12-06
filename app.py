import runpy
from pathlib import Path

import streamlit as st

from src.jpx_app.components.layout import masthead, navigation
from src.jpx_app.config import validate_root

st.set_page_config(page_title="JPX Intelligence", layout="wide")

PAGES = {
    "Resumen": "01_resumen",
    "OMD1 · Resultados": "02_omd1_resultados",
    "OMD1 · Spreads diarios": "03_omd1_spreads",
    "OMD2 · Perfiles": "04_omd2_perfiles",
    "OMD2 · Transiciones": "05_omd2_transiciones",
    "OMD2 · Validación": "06_omd2_validacion",
    "Ranking por acción": "07_ranking_accion",
    "Acerca de / Datos": "08_acerca_de_datos",
}
DESCRIPTIONS = {
    "Resumen": "Indicadores del ranking histórico y de la evolución de los perfiles de liquidez y volatilidad.",
    "OMD1 · Resultados": "Selección, confirmación y prueba del candidato congelado frente a Momentum.",
    "OMD1 · Spreads diarios": "Compara el diferencial diario por configuración, ventana y universo.",
    "OMD2 · Perfiles": "Composición de los grupos y medianas de sus variables.",
    "OMD2 · Transiciones": "Cambios de grupo y proporciones entre cortes compatibles.",
    "OMD2 · Validación": "Evidencia sobre permanencia, cobertura y sensibilidad de los perfiles.",
    "Ranking por acción": "Busca una acción por código o nombre e inspecciona su ficha histórica.",
    "Acerca de / Datos": "Procedencia, corte y límites de los resultados del proyecto.",
}
page = navigation(PAGES)
masthead(page, DESCRIPTIONS[page])

try:
    validate_root()
    runpy.run_path(str(Path(__file__).parent / "app_pages" / (PAGES[page] + ".py")))
except (OSError, ValueError, KeyError, TypeError) as error:
    st.error(f"No se pudo cargar esta vista: {error}")
