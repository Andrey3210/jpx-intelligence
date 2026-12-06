# JPX Intelligence

Explorador Streamlit de resultados históricos de OMD1 y OMD2. La carpeta
\`docs/\` contiene la vista pública estática para GitHub Pages.

Para ejecutar la app interactiva, coloca tu copia autorizada de RUN_JPX junto
a jpx_app. También se puede indicar otra ubicación con JPX_RUN_ROOT.
Usa Python 3.11.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
cd jpx_app
..\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.headless true
```

El ranking requiere el artefacto verificado de 1.991 acciones del 24 de junio
de 2022, configuración NEU_TAIL. Este repositorio publica el código y un
resumen agregado. Los datos de la competencia y los artefactos por acción
se conservan en el paquete autorizado del proyecto.
