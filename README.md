# JPX Intelligence · Grupo 5

Dashboard Streamlit de los resultados históricos de OMD1 y OMD2. Incluye
ranking de 1.991 acciones, spreads diarios, perfiles, transiciones y exportación.

Con Python 3.11, ejecuta desde la raíz del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-app.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

La app usa los resultados del proyecto en public_artifacts. El ranking
corresponde al 24 de junio de 2022 y al candidato NEU_TAIL. Los archivos
originales de la competencia están disponibles en la fuente oficial de Kaggle:
https://www.kaggle.com/competitions/jpx-tokyo-stock-exchange-prediction/data

Para usar el paquete local completo, configura `JPX_RUN_ROOT` con la ruta a
la carpeta extraída `RUN_JPX` antes de iniciar Streamlit. Si ves un error de
archivo faltante, comprueba que esa ruta contenga `04_RESULTADOS_FINALES` y
`resultados_app`. El ranking admite el corte histórico validado del paquete.

Ejecuta `python e2e/smoke.py` desde el entorno virtual para repetir las pruebas.
Las tablas de verificación y el resumen se escriben en `outputs/e2e/`.

