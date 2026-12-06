from pathlib import Path
import runpy

import streamlit as st

st.set_page_config(page_title="JPX Intelligence", layout="wide")

PAGES = {'Resumen': '01_resumen', 'OMD1 · Resultados': '02_omd1_resultados', 'OMD1 · Spreads diarios': '03_omd1_spreads', 'OMD2 · Perfiles': '04_omd2_perfiles', 'OMD2 · Transiciones': '05_omd2_transiciones', 'OMD2 · Validación': '06_omd2_validacion', 'Ranking por acción': '07_ranking_accion', 'Acerca de / Datos': '08_acerca_de_datos'}
page = st.sidebar.radio("Navegación", PAGES)
st.caption("JPX INTELLIGENCE  /  INVESTIGACIÓN HISTÓRICA")
st.title(page)
st.caption("Resultados históricos del proyecto JPX. Uso de investigación, sin recomendaciones de inversión.")

try:
    runpy.run_path(str(Path(__file__).parent / "app_pages" / (PAGES[page] + ".py")))
except (OSError, ValueError, KeyError) as error:
    st.error(f"No se pudo cargar esta vista: {error}")
