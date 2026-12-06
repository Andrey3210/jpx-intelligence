from pathlib import Path

import pandas as pd
import streamlit as st

from ..config import RESULTS, ROOT
from ..data_access.artifacts import metadata, table


def show_table(frame: pd.DataFrame, path: Path, *, view: str = "rows") -> None:
    st.caption(f"Fuente: {path.relative_to(ROOT)} · {len(frame):,} filas")
    if frame.empty:
        st.info("No hay filas para los filtros seleccionados.")
        return
    st.dataframe(frame, hide_index=True, width="stretch")
    st.download_button(
        "Descargar CSV de esta vista",
        frame.to_csv(index=False),
        path.name,
        "text/csv",
        key=f"{path}:{view}",
    )


def filters(frame: pd.DataFrame, columns: tuple[str, ...]) -> pd.DataFrame:
    for col in columns:
        if col in frame and not frame.empty:
            options = sorted(frame[col].dropna().unique())
            selected = st.multiselect(
                col.replace("_", " ").capitalize(), options, key=col
            )
            if selected:
                frame = frame[frame[col].isin(selected)]
    return frame


def browse_results(files: dict[str, str], columns: tuple[str, ...] = ()) -> None:
    with st.container(border=True):
        label = st.selectbox("Evidencia", list(files))
        path = RESULTS / files[label]
        frame = filters(table(path), columns) if path.suffix == ".csv" else None
    if path.suffix == ".json":
        st.caption(f"Fuente: {path.relative_to(ROOT)}")
        st.json(metadata(path))
    else:
        show_table(frame, path)
