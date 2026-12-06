import pandas as pd

from ..config import RANKING, RANKING_HASH, RANK_COLUMNS
from ..data_access.artifacts import digest, table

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


