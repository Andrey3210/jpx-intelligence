"""Dashboard for the frozen JPX research outputs."""

from pathlib import Path

import pandas as pd
import streamlit as st

from data import RANKING, RESULTS, ROOT, digest, metadata, ranking, spread_path, table

st.set_page_config(page_title="JPX Intelligence", layout="wide")


def show_table(frame: pd.DataFrame, path: Path) -> None:
    st.caption(f"Fuente: {path.relative_to(ROOT)} · {len(frame):,} filas")
    if frame.empty:
        st.info("No hay filas para los filtros seleccionados.")
        return
    st.dataframe(frame, hide_index=True, width="stretch")
    st.download_button("Descargar CSV de esta vista", frame.to_csv(index=False),
                       path.name, "text/csv", key=str(path))


def filters(frame: pd.DataFrame, columns: tuple[str, ...]) -> pd.DataFrame:
    for col in columns:
        if col in frame and not frame.empty:
            options = sorted(frame[col].dropna().unique())
            selected = st.multiselect(col.replace("_", " ").capitalize(), options, key=col)
            if selected:
                frame = frame[frame[col].isin(selected)]
    return frame


def browse_results(files: dict[str, str], columns: tuple[str, ...] = ()) -> None:
    label = st.selectbox("Evidencia", list(files))
    path = RESULTS / files[label]
    if path.suffix == ".json":
        st.caption(f"Fuente: {path.relative_to(ROOT)}")
        st.json(metadata(path))
    else:
        show_table(filters(table(path), columns), path)


def ranking_view() -> None:
    frame = ranking()
    st.caption("24 de junio de 2022 · NEU_TAIL · universo principal · puesto 1 = mejor score")
    st.code(digest(RANKING, RANKING.stat().st_mtime_ns), language=None)
    query = st.text_input("Buscar por código o nombre").strip()
    lower, upper = st.slider("Rango de puestos", 1, len(frame), (1, len(frame)))
    frame = filters(frame, ("sector",))
    frame = frame[frame["ranking"].between(lower, upper)]
    if query:
        match = frame["codigo"].str.contains(query, regex=False, na=False)
        match |= frame["nombre"].str.contains(query, case=False, regex=False, na=False)
        frame = frame[match]
    show_table(frame, RANKING)
    if not frame.empty:
        labels = frame.set_index("codigo")["nombre"].to_dict()
        code = st.selectbox("Detalle por acción", list(labels), index=None,
                            format_func=lambda key: f"{key} · {labels[key]}")
        if code is not None:
            detail = frame.loc[frame["codigo"].eq(code)].T
            detail.columns = ["Valor"]
            st.table(detail.astype(str))


def spreads_view() -> None:
    stage = st.selectbox("Ejecución", ("Selección principal", "Confirmación secundaria"))
    run = ("omd1_seleccion_run1" if stage == "Selección principal"
           else "omd1_confirmacion_run1")
    path = spread_path(run)
    frame = table(path, "Date", "spread", "config_id", "corte", "universo").copy()
    frame["Date"] = pd.to_datetime(frame["Date"], errors="raise")
    start, end = frame["Date"].min().date(), frame["Date"].max().date()
    st.caption(f"Fechas disponibles: {start} a {end}")
    dates = st.date_input("Periodo", (start, end), min_value=start, max_value=end)
    if len(dates) != 2:
        st.info("Selecciona la fecha final.")
        return
    frame = filters(frame, ("config_id", "corte", "universo"))
    frame = frame[frame["Date"].between(*map(pd.Timestamp, dates))]
    if not frame.empty:
        series = frame.assign(series=frame["config_id"] + " · " + frame["corte"])
        st.line_chart(series, x="Date", y="spread", color="series")
        summary = series.groupby("series")["spread"].agg(["count", "mean", "std"])
        summary.columns = ["Observaciones", "Media", "Desv. estándar"]
        st.caption("Estadísticos calculados sobre los spreads diarios filtrados.")
        st.dataframe(summary, width="stretch")
    show_table(frame, path)


PAGES = ("Resumen", "OMD1 · Resultados", "OMD1 · Spreads diarios",
         "OMD2 · Perfiles", "OMD2 · Transiciones", "OMD2 · Validación",
         "Ranking por acción", "Acerca de / Datos")

page = st.sidebar.radio("Navegación", PAGES)
st.caption("JPX INTELLIGENCE  /  INVESTIGACIÓN HISTÓRICA")
st.title(page)
st.caption("Resultados históricos del proyecto JPX. Uso de investigación, sin recomendaciones de inversión.")

try:
    if page == "Resumen":
        st.write("Explora el ranking de acciones japonesas y la evolución de sus perfiles de liquidez y volatilidad.")
        omd1 = metadata(RESULTS / "omd1_decision.json")
        omd2 = metadata(RESULTS / "omd2_decision.json")
        left, middle, right = st.columns(3)
        left.metric("OMD1 · confirmación", "Cumple" if omd1["cumple_meta"] else "No cumple")
        middle.metric("OMD2 · decisión congelada", "Cumple" if omd2["cumple_meta"] else "No cumple")
        right.metric("Ranking · 24/06/2022", f"{len(ranking()):,} acciones")
        st.caption("Fuentes: decisiones congeladas de OMD1 y OMD2 y ranking validado del paquete RUN_JPX.")
        st.write("Consulta OMD2 · Validación para ver los resultados de la evaluación posterior de 2021–2022.")
    elif page == "OMD1 · Resultados":
        st.write("Sharpe JPX divide la media del spread diario entre su desviación estándar. La comparación usa Momentum como referencia.")
        browse_results({
            "Decisión congelada": "omd1_decision.json", "Selección principal": "omd1_seleccion_principal.csv",
            "Confirmación secundaria": "omd1_confirmacion_secundario.csv",
            "Prueba final principal": "omd1_final_principal.csv",
            "Intervalos · prueba principal": "omd1_final_bootstrap.csv",
            "Intervalos · universo secundario": "omd1_bootstrap_secundario.csv",
            "Manifiesto": "manifiesto_omd1.json",
        }, ("config_id", "corte", "universo"))
    elif page == "OMD1 · Spreads diarios":
        spreads_view()
    elif page == "OMD2 · Perfiles":
        st.write("Composición de los grupos y medianas de volatilidad, importe negociado y rango.")
        browse_results({"Perfiles": "perfiles.csv"},
                       ("universo", "etapa", "corte", "ventana", "minobs"))
    elif page == "OMD2 · Transiciones":
        st.write("Frecuencias y proporciones del grupo de origen al grupo de destino.")
        path = RESULTS / "transiciones.csv"
        frame = table(path, "desde", "hacia", "n", "proporcion")
        dimensions = ("universo", "etapa", "corte_A", "corte_B", "ventana", "minobs")
        for dimension in dimensions:
            choices = sorted(frame[dimension].dropna().unique())
            selected = st.selectbox(dimension.replace("_", " ").capitalize(), choices)
            frame = frame[frame[dimension].eq(selected)]
        if not frame.empty:
            matrix = frame.pivot(index="desde", columns="hacia", values="proporcion")
            st.caption("Matriz de proporciones por grupo de origen y destino.")
            st.dataframe(matrix.style.format("{:.1%}"), width="stretch")
        show_table(frame, path)
    elif page == "OMD2 · Validación":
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
    elif page == "Ranking por acción":
        ranking_view()
    else:
        st.write("Resultados congelados de JPX/Kaggle. Corte del ranking: 2022-06-24.")
        st.caption("Metadatos de resultados_app/ranking_metadata.json")
        st.json(metadata(RANKING.with_name("ranking_metadata.json")), expanded=False)
        st.write("El informe completo está incluido en el paquete RUN_JPX del proyecto.")
        st.info("Explicaciones por acción y cotizaciones en vivo: sin artefactos validados disponibles.")
except (OSError, ValueError, KeyError) as error:
    st.error(f"No se pudo cargar esta vista: {error}")
