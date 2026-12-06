import pandas as pd
import streamlit as st

from src.jpx_app.components.tables import browse_results
from src.jpx_app.config import RESULTS
from src.jpx_app.data_access.artifacts import omd2_status

status = omd2_status()
candidate = status["candidato"]
st.success(f"OMD2: {status['estado_corto']}")
st.caption(status["nota_larga"])
with st.container(border=True):
    st.subheader("Criterios del informe final")
    st.write(
        f"Conjunto **{candidate['conjunto']}** · **{candidate['modelo']}** · "
        f"**k={candidate['k']}**"
    )
    criteria = pd.DataFrame(status["criterios"]).astype(str)
    st.dataframe(criteria, hide_index=True, width="stretch")
    st.caption(f"Fuente: {status['fuente_principal']}")
browse_results(
    {
        "Holdout 2022": "holdout_2022.csv",
        "Referencia histórica": "referencia_2017_2021.csv",
        "Sensibilidad": "sensibilidad_ventana_minobs.csv",
        "Admisión principal": "omd2_admision_principal.csv",
        "Admisión secundaria": "omd2_admision_secundario.csv",
        "ARI principal": "omd2_ari_principal.csv",
        "ARI secundario": "omd2_ari_secundario.csv",
        "Reproducibilidad": "reproducibilidad_run1_run2.json",
    },
    ("universo", "etapa", "ventana", "minobs"),
)
with st.expander("Figuras de validación"):
    for figure in (
        "fig_permanencia_2022.png",
        "fig_transiciones_2022.png",
        "fig_cobertura_minobs.png",
    ):
        image = RESULTS.parent / "evidencias" / figure
        if image.is_file():
            st.image(str(image), caption=figure)
