import pandas as pd
import streamlit as st

from src.jpx_app.config import RANKING, RESULTS, ROOT
from src.jpx_app.data_access.artifacts import digest, metadata, spread_path, table
from src.jpx_app.validation.ranking import ranking
from src.jpx_app.components.tables import browse_results, filters, show_table

with st.container(border=True):
    st.subheader("Filtros del spread")
    source_col, date_col = st.columns(2)
    stage = source_col.selectbox("Ejecución", ("Selección principal", "Confirmación secundaria"))
    run = ("omd1_seleccion_run1" if stage == "Selección principal"
           else "omd1_confirmacion_run1")
    path = spread_path(run)
    frame = table(path, "Date", "spread", "config_id", "corte", "universo").copy()
    frame["Date"] = pd.to_datetime(frame["Date"], errors="raise")
    start, end = frame["Date"].min().date(), frame["Date"].max().date()
    dates = date_col.date_input("Periodo", (start, end), min_value=start, max_value=end)
    frame = filters(frame, ("config_id", "corte", "universo"))
if len(dates) != 2:
    st.info("Selecciona la fecha final.")
    st.stop()
frame = frame[frame["Date"].between(*map(pd.Timestamp, dates))]
if not frame.empty:
    series = frame.assign(series=frame["config_id"] + " · " + frame["corte"])
    st.line_chart(series, x="Date", y="spread", color="series")
    summary = series.groupby("series")["spread"].agg(["count", "mean", "std"])
    summary.columns = ["Observaciones", "Media", "Desv. estándar"]
    st.caption("Estadísticos calculados sobre los spreads diarios filtrados.")
    st.dataframe(summary, width="stretch")
show_table(frame, path)

