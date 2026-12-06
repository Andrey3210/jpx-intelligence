import altair as alt
import pandas as pd
import streamlit as st

from src.jpx_app.components.layout import context
from src.jpx_app.config import RESULTS
from src.jpx_app.data_access.artifacts import metadata, table
from src.jpx_app.validation.ranking import ranking

omd1 = metadata(RESULTS / "omd1_decision.json")
omd2 = metadata(RESULTS / "omd2_decision.json")
holdout = table(RESULTS / "holdout_2022.csv", "universo", "permanencia_refit")
secondary = holdout.loc[holdout["universo"].eq("secundario")].iloc[0]
context("Corte 24/06/2022", "Configuración NEU_TAIL", "Fuente RUN_JPX")

left, middle, right = st.columns(3)
gain = omd1["mejora_media_V1_V3"]
left.metric(
    "OMD1 · Mejora de Sharpe",
    f"{gain:+.3f}".replace(".", ","),
    help="Media frente a Momentum en V1–V3 del universo secundario.",
)
middle.metric(
    "OMD2 · Permanencia posterior",
    f"{secondary['permanencia_refit']:.1%}".replace(".", ","),
    help="Holdout 2021–2022 del universo secundario.",
)
right.metric(
    "Ranking histórico",
    f"{len(ranking()):,}".replace(",", "."),
    help="Acciones elegibles en el universo principal al 24/06/2022.",
)

chart_col, decision_col = st.columns([1.6, 1])
with chart_col.container(border=True):
    st.subheader("Mejora por ventana")
    observations = pd.DataFrame(
        {
            "Ventana": ["V1", "V2", "V3"],
            "Mejora": [omd1["mejoras_por_ventana"][key] for key in ("V1", "V2", "V3")],
        }
    )
    chart = (
        alt.Chart(observations)
        .mark_bar(color="#a1273d", cornerRadiusEnd=4)
        .encode(
            x=alt.X("Mejora:Q", title="Diferencia de Sharpe JPX frente a Momentum"),
            y=alt.Y("Ventana:N", sort=["V1", "V2", "V3"], title=None),
            tooltip=["Ventana", alt.Tooltip("Mejora:Q", format=".3f")],
        )
        .properties(height=148)
    )
    st.altair_chart(chart, width="stretch")
    st.caption("Universo secundario · Fuente: omd1_decision.json")

with decision_col.container(border=True):
    st.subheader("Decisiones del modelo")
    st.write(
        "**OMD1 · Confirmación:**", "Cumple" if omd1["cumple_meta"] else "No cumple"
    )
    st.write(
        "**OMD2 · Decisión congelada:**",
        "Cumple" if omd2["cumple_meta"] else "No cumple",
    )
    st.caption(
        "La permanencia del holdout corresponde a una evaluación posterior. "
        "Fuentes: omd1_decision.json, omd2_decision.json y holdout_2022.csv."
    )

st.caption("Resultados de investigación histórica. Uso académico.")
