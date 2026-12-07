import hashlib
from pathlib import Path
from datetime import datetime

archivos_proyecto = [
    "app.py",
    "app_segura.py",
    "consulta_api.py",
    "grafico_azucar.py",
    "evolucion_precio_azucar.png",
    "Importaciones_Azucar_Completo.xlsx",
    "notas_codigos.txt",
    "iniciar_app.bat",
    "README.md",
    "PORTFOLIO.md",
    "Portfolio Técnico y de Negocio — SugarAnalytics.pdf",
]

lineas = [
    "REGISTRO DE INTEGRIDAD SHA-256 - SUGARANALYTICS",
    f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
    "-" * 65,
]

for archivo in archivos_proyecto:
    ruta = Path(archivo)
    if ruta.exists():
        huella = hashlib.sha256(ruta.read_bytes()).hexdigest()
        lineas.append(f"{archivo}: {huella}")
    else:
        lineas.append(f"{archivo}: [NO ENCONTRADO]")

texto = "\n".join(lineas)
print(texto)
Path("registro_sha256.txt").write_text(texto, encoding="utf-8")