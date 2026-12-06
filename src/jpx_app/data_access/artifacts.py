import hashlib
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from ..config import ROOT

OMD2_STATUS = Path(__file__).with_name("omd2_estado_final.json")

NUMERIC_FIELDS = {
    "ranking",
    "score",
    "percentil",
    "spread",
    "n",
    "proporcion",
    "cobertura_A",
    "cobertura_B",
    "permanencia_refit",
}
SCHEMAS = {
    "spreads.csv": ("Date", "spread", "config_id", "corte", "universo"),
    "perfiles.csv": (
        "grupo",
        "n",
        "pct",
        "vol_mediana",
        "importe_mediano",
        "rango_mediano",
        "universo",
        "etapa",
        "corte",
        "ventana",
        "minobs",
    ),
    "transiciones.csv": (
        "desde",
        "hacia",
        "n",
        "proporcion",
        "universo",
        "etapa",
        "corte_A",
        "corte_B",
        "ventana",
        "minobs",
    ),
    "holdout_2022.csv": (
        "universo",
        "corte_A",
        "corte_B",
        "cobertura_A",
        "cobertura_B",
        "permanencia_refit",
        "ari_refit",
        "silhouette_A",
        "silhouette_B",
    ),
}


@st.cache_data(show_spinner=False)
def read_table(path: Path, version: int, required: tuple[str, ...]) -> pd.DataFrame:
    frame = pd.read_csv(path, dtype={"codigo": "string"})
    expected = set(required).union(SCHEMAS.get(path.name, ()))
    missing = expected.difference(frame.columns)
    if missing:
        raise ValueError(
            f"Columnas faltantes en {path.name}: {', '.join(sorted(missing))}"
        )
    if frame.empty:
        raise ValueError(f"{path.name} está vacío.")
    for column in NUMERIC_FIELDS.intersection(frame.columns):
        if not pd.api.types.is_numeric_dtype(frame[column]):
            raise ValueError(f"La columna {column} de {path.name} debe ser numérica.")
    for column in {"Date", "fecha", "corte_A", "corte_B"}.intersection(expected):
        if (
            pd.to_datetime(frame[column], format="%Y-%m-%d", errors="coerce")
            .isna()
            .any()
        ):
            raise ValueError(f"Hay fechas inválidas en {path.name}, columna {column}.")
    return frame


@st.cache_data(show_spinner=False)
def parquet_summary(path: Path, version: int) -> dict:
    from pyarrow import parquet

    source = parquet.ParquetFile(path)
    return {
        "Filas": source.metadata.num_rows,
        "Grupos de filas": source.metadata.num_row_groups,
        "Columnas": {field.name: str(field.type) for field in source.schema_arrow},
    }


def table(path: Path, *required: str) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(
            f"Falta el archivo {path.name}. Comprueba JPX_RUN_ROOT."
        )
    return read_table(path, path.stat().st_mtime_ns, required)


def metadata(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as error:
        raise ValueError(f"El archivo {path.name} contiene JSON inválido.") from error
    if not isinstance(value, dict):
        raise TypeError(f"El archivo {path.name} debe contener un objeto JSON.")
    return value


def omd2_status() -> dict:
    return metadata(OMD2_STATUS)


@st.cache_data(show_spinner=False)
def digest(path: Path, version: int) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def spread_path(stage: str) -> Path:
    matches = sorted(ROOT.glob("10.*/ejecuciones/" + stage + "/spreads.csv"))
    if len(matches) != 1:
        raise FileNotFoundError(f"Se esperaba un archivo de spreads para {stage}.")
    return matches[0]
