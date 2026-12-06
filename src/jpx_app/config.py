import os
from pathlib import Path

ROOT = Path(os.environ.get("JPX_RUN_ROOT", Path(__file__).resolve().parents[2] / "public_artifacts"))
RESULTS = ROOT / "04_RESULTADOS_FINALES" / "resultados"
RANKING = ROOT / "resultados_app" / "ranking_por_accion.csv"
RANKING_HASH = "4dd49b3d84ff12c4927516184fb696a0bfa5bd21f466eced8ef80628cc6c7e35"
RANK_COLUMNS = ("fecha", "codigo", "nombre", "sector", "score", "percentil",
                "ranking", "universo", "config_id")
