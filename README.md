# JPX Intelligence · Grupo 5

Dashboard Streamlit de los resultados históricos de OMD1 y OMD2. Incluye
ranking de 1.991 acciones, spreads diarios, perfiles, transiciones y exportación.

Con Python 3.11, ejecuta desde la raíz del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run jpx_app/app.py
```

La app usa los resultados del proyecto en public_artifacts. El ranking
corresponde al 24 de junio de 2022 y al candidato NEU_TAIL. Los archivos
originales de la competencia están disponibles en la fuente oficial de Kaggle:
https://www.kaggle.com/competitions/jpx-tokyo-stock-exchange-prediction/data
