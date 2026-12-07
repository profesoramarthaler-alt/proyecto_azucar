# Análisis Técnico: Evolución de Precios del Azúcar en Argentina (Mayo - Septiembre 2026)

## 📌 Descripción del Proyecto
Este repositorio presenta un análisis técnico y una aplicación interactiva en **Python y Streamlit** sobre la evolución del precio minorista promedio del azúcar blanco común (1 kg) en Argentina durante el período comprendido entre **mayo y septiembre de 2026**. El objetivo principal es contrastar las series de precios oficiales del **INDEC (IPC - GBA)** con los registros de importación, incorporar la consulta automatizada a una API económica pública y proyectar escenarios de costos para la toma de decisiones.

Además de analizar los datasets históricos del INDEC, sumamos una etapa de automatización conectándonos a una API pública mediante un script en Python, permitiendo extraer datos directamente desde la web en formato JSON y estructurarlos de manera dinámica utilizando Pandas. Asimismo, el sistema incorpora un simulador multi-insumo con proyección a partir de enero de 2027, control de acceso con contraseñas protegidas mediante *hash* **SHA-256**, aislamiento de archivos privados por sesión y exportación de resultados a Excel (`.xlsx`).

---

## 📊 Visualización de Datos
El siguiente gráfico, generado en **Python (Matplotlib)** a `300 dpi`, muestra la evolución del precio promedio mensual en Pesos Argentinos (ARS):

![Evolución del Precio del Azúcar](evolucion_precio_azucar.png)

* **Período analizado:** Mayo 2026 – Septiembre 2026.
* **Evolución del precio:** Crecimiento sostenido desde **$1.520,00 ARS** iniciales hasta **$1.598,00 ARS** al cierre de septiembre (+$78,00 ARS acumulados / +5,13%).
* **Automatización e integración:** Conexión mediante `requests` y `pandas` a una API pública (`argentinadatos.com`) para extraer datos en formato JSON y estructurar tablas dinámicas de inflación y proyección.

---

## 🛠️ Stack Tecnológico y Herramientas
* **Lenguaje y librerías:** Python, Streamlit, Pandas, Matplotlib, Requests y OpenPyXL.
* **Microsoft Excel:** Limpieza inicial, estructuración del dataset principal, cruce con datos de importación y exportación de reportes `.xlsx`.
* **Seguridad e integridad:** Autenticación por rol, encriptación de claves con **SHA-256** y verificación de integridad de archivos (`seguridad_huellas.py` / `registro_sha256.txt`).
* **Control de versiones y ejecución:** Git & GitHub, junto con el lanzador `iniciar_app.bat` para ejecución local en Windows.

---

## 🛡️ Marco Normativo y Buenas Prácticas
* **Ley N.° 25.326 (Protección de los Datos Personales):** Resguardo de confidencialidad y finalidad mediante el aislamiento de planillas cargadas en la memoria volátil de cada sesión.
* **Resolución AAIP N.° 47/2018:** Buenas prácticas de seguridad informática aplicadas al control de acceso y al resguardo de credenciales mediante *hash* SHA-256.
* **Ley N.° 11.723 y Ley N.° 25.036:** Respaldo de autoría y trazabilidad del código fuente mediante historial de Git y registro de huellas digitales SHA-256.

---

## 📂 Estructura del Repositorio (`SugarAnalytics_Final`)
```text
├── app_segura.py                      # Aplicación principal con login, simulador multi-insumo y exportación Excel
├── app.py                             # Versión inicial de demostración de consulta de inflación y proyección
├── app_demo_inversores.py             # Vista enfocada en presentación de proyección de costos
├── consulta_api.py                    # Script de consulta a API económica y estructuración con Pandas
├── grafico_azucar.py                  # Script de Matplotlib para generar la visualización histórica
├── evolucion_precio_azucar.png        # Gráfico exportado en alta resolución (dpi=300)
├── Importaciones_Azucar_Completo.xlsx # Libro de datos históricos, importaciones y resúmenes
├── seguridad_huellas.py               # Script que genera las huellas SHA-256 de los archivos del proyecto
├── registro_sha256.txt                # Registro de hashes de integridad de archivos
├── iniciar_app.bat                    # Lanzador directo de la aplicación en Windows
├── PORTFOLIO.md / Portfolio.pdf       # Memoria técnica y enfoque de negocio del proyecto
├── GUÍA PASO A PASO.docx              # Guía metodológica y estructura para exposición oral
├── notas_codigos.txt                  # Comandos y dirección local de referencia
└── README.md                          # Documentación oficial del repositorio
Technical Analysis: Evolution of Sugar Prices in Argentina (May - September 2026)
📌 Project Overview
This repository presents a technical analysis and an interactive Python and Streamlit application focused on the historical retail price evolution of standard white sugar (1 kg) in Argentina during the period from May to September 2026. The primary objective is to contrast official price series from INDEC (CPI - GBA) with import records, integrate automated queries to a public macroeconomic API, and simulate cost projection scenarios to support decision-making.

In addition to analyzing historical INDEC datasets, we added an automation phase by connecting to a public API via a Python script, allowing dynamic extraction of JSON data from the web and structured processing with Pandas. Furthermore, the system incorporates a multi-commodity simulator projecting monthly figures starting in January 2027, role-based access control with SHA-256 hashed passwords, session-isolated handling of private files, and Excel (.xlsx) export capabilities.

📊 Data Visualization & Key Findings
The following chart, generated with Python (Matplotlib) at 300 dpi, illustrates the average monthly price trajectory in Argentine Pesos (ARS):

Analyzed period: May 2026 – September 2026.

Price trajectory: Steady increase from $1,520.00 ARS initially up to $1,598.00 ARS at the close of September (+$78.00 ARS cumulative / +5.13%).

API integration & automation: Dynamic querying via requests and pandas against a public API (argentinadatos.com) to retrieve JSON payloads and structure time-series inflation and cost projection tables.

🛠️ Tech Stack & Tooling
Language & libraries: Python, Streamlit, Pandas, Matplotlib, Requests, and OpenPyXL.

Microsoft Excel: Initial data cleansing, primary dataset structuring, cross-validation with import records, and .xlsx report exports.

Security & file integrity: Role-based authentication, SHA-256 password hashing, and file integrity verification (seguridad_huellas.py / registro_sha256.txt).

Version control & launch: Git & GitHub, paired with iniciar_app.bat for local execution on Windows.

🛡️ Regulatory Framework & Best Practices
Law No. 25,326 (Personal Data Protection Act): Purpose limitation and confidentiality safeguards by isolating uploaded spreadsheets within volatile session memory.

AAIP Resolution No. 47/2018: Information security best practices applied to access control and cryptographic credential storage via SHA-256 hashing.

Laws No. 11,723 & No. 25,036 (Intellectual Property & Software Protection): Authorship traceability and source-code auditability supported by Git commit history and SHA-256 integrity digests.

Repository Structure

├── app_segura.py                      # Main app with role login, multi-commodity simulator & Excel export
├── app.py                             # Initial prototype demonstrating inflation API queries and projection
├── app_demo_inversores.py             # Presentation-oriented view for cost projections
├── consulta_api.py                    # Script for public API requests and Pandas DataFrame structuring
├── grafico_azucar.py                  # Matplotlib script generating the historical price chart
├── evolucion_precio_azucar.png        # High-resolution exported chart (dpi=300)
├── Importaciones_Azucar_Completo.xlsx # Workbook containing historical prices, imports & summaries
├── seguridad_huellas.py               # Script computing SHA-256 hashes across project files
├── registro_sha256.txt                # Output log storing SHA-256 file integrity digests
├── iniciar_app.bat                    # Windows batch launcher for starting the Streamlit app
├── PORTFOLIO.md / Portfolio.pdf       # Technical and business overview of the project
├── GUÍA PASO A PASO.docx              # Step-by-step methodology guide and oral presentation outline
├── notas_codigos.txt                  # Reference commands and local server URL
└── README.md                          # Official repository documentation