"""Read only the curated JPX artifacts used by the dashboard."""

import hashlib
import json
import os
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(os.environ.get("JPX_RUN_ROOT", Path(__file__).resolve().parents[1] / "public_artifacts"))
RESULTS = ROOT / "04_RESULTADOS_FINALES" / "resultados"
RANKING = ROOT / "resultados_app" / "ranking_por_accion.csv"
RANKING_HASH = "4dd49b3d84ff12c4927516184fb696a0bfa5bd21f466eced8ef80628cc6c7e35"
RANK_COLUMNS = ("fecha", "codigo", "nombre", "sector", "score", "percentil",
                "ranking", "universo", "config_id")


@st.cache_data(show_spinner=False)
def read_table(path: Path, version: int, required: tuple[str, ...]) -> pd.DataFrame:
    frame = pd.read_csv(path, dtype={"codigo": "string"})
    missing = set(required).difference(frame.columns)
    if missing:
        raise ValueError(f"Columnas faltantes en {path.name}: {', '.join(sorted(missing))}")
    if frame.empty:
        raise ValueError(f"{path.name} está vacío.")
    return frame


def table(path: Path, *required: str) -> pd.DataFrame:
    return read_table(path, path.stat().st_mtime_ns, required)


def metadata(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


@st.cache_data(show_spinner=False)
def digest(path: Path, version: int) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def ranking() -> pd.DataFrame:
    frame = table(RANKING, *RANK_COLUMNS)
    if digest(RANKING, RANKING.stat().st_mtime_ns) != RANKING_HASH:
        raise ValueError("El SHA-256 del ranking difiere del artefacto validado.")
    if (
        len(frame) != 1991
        or frame["codigo"].duplicated().any()
        or set(frame["ranking"]) != set(range(1, 1992))
        or set(frame["fecha"]) != {"2022-06-24"}
        or set(frame["config_id"]) != {"NEU_TAIL"}
        or set(frame["universo"]) != {"principal"}
    ):
        raise ValueError("El ranking no coincide con el corte validado.")
    return frame.sort_values("ranking")


def spread_path(stage: str) -> Path:
    matches = sorted(ROOT.glob("10.*/ejecuciones/" + stage + "/spreads.csv"))
    if len(matches) != 1:
        raise FileNotFoundError(f"Se esperaba un archivo de spreads para {stage}.")
    return matches[0]
