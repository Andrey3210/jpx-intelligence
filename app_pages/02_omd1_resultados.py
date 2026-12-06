import streamlit as st

from src.jpx_app.components.tables import browse_results, show_table
from src.jpx_app.config import RESULTS
from src.jpx_app.data_access.artifacts import metadata, table

st.write(
    "Sharpe JPX divide la media del spread diario entre su desviación estándar. La comparación usa Momentum como referencia."
)
decision = metadata(RESULTS / "omd1_decision.json")
st.write(f"**Candidato congelado:** {decision['candidato_congelado']}")
comparisons = {
    "Selección · universo principal": "omd1_seleccion_principal.csv",
    "Confirmación · universo secundario": "omd1_confirmacion_secundario.csv",
}
with st.container(border=True):
    stage = st.selectbox("Contexto de evaluación", list(comparisons), index=1)
    source = RESULTS / comparisons[stage]
    comparison = table(source, "config_id")
    cuts = [
        column.removeprefix("Sharpe_")
        for column in comparison
        if column.startswith("Sharpe_") and f"mejora_{column[7:]}" in comparison
    ]
    cut = st.selectbox("Corte", cuts)
    columns = ["config_id", f"Sharpe_{cut}", f"mejora_{cut}"]
    st.caption(f"{stage} · Corte {cut} · Referencia Momentum")
    show_table(comparison[columns], source, view="cut")

st.subheader("Resultados y evidencias")
browse_results(
    {
        "Decisión congelada": "omd1_decision.json",
        "Selección principal": "omd1_seleccion_principal.csv",
        "Confirmación secundaria": "omd1_confirmacion_secundario.csv",
        "Prueba final principal": "omd1_final_principal.csv",
        "Intervalos · prueba principal": "omd1_final_bootstrap.csv",
        "Intervalos · universo secundario": "omd1_bootstrap_secundario.csv",
        "Manifiesto": "manifiesto_omd1.json",
    },
    ("config_id", "corte", "universo"),
)
