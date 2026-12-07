# Portfolio del Proyecto — SugarAnalytics

## 1. Qué es SugarAnalytics
Solución de análisis y proyección de precios del azúcar en Argentina que combina series históricas oficiales del INDEC (mayo a septiembre de 2026, de $1.520,00 a $1.598,00 ARS/kg), registros de importaciones y consulta automatizada a APIs económicas en formato JSON con Python (`pandas`, `requests`, `matplotlib` y `streamlit`).

## 2. Problema que resuelve para el negocio
Las empresas que dependen del azúcar o de insumos sensibles a la inflación y al comercio exterior (alimentos, bebidas, panificados, golosinas, mayoristas) suelen calcular costos y compras en planillas aisladas sin automatización. SugarAnalytics centraliza la consulta de índices externos, proyecta precios según inflación y permite simular el impacto sobre el consumo propio.

## 3. Cómo se vende (Modelo comercial)
* **Suscripción mensual B2B:** acceso al tablero con actualización de datos macroeconómicos, simulador de costos y exportación a Excel.
* **Reporte + tablero a medida:** servicio mensual de análisis e informe ejecutivo para pymes sin equipo interno de datos.
* **Expansión:** replicar el mismo motor de análisis y proyección a otras materias primas o insumos críticos.

## 4. Seguridad y protección del proyecto
* **Control de acceso:** inicio de sesión por rol (inversor/evaluador vs. cliente) con contraseñas verificadas por hash SHA-256.
* **Privacidad de datos:** los archivos cargados por un cliente se procesan en su sesión privada sin mezclarse con otros usuarios.
* **Integridad y propiedad:** control de versiones en Git/GitHub y registro de huellas SHA-256 (`registro_sha256.txt`) para respaldar la autoría y el estado de cada entrega.

## 5. Guion corto para exponer ante inversores
1. **El problema:** *"El azúcar impacta directo en los costos de producción y reposición; hacerlo a mano retrasa decisiones de compra y precios."*
2. **La solución en vivo:** *"Mostramos el gráfico histórico (mayo–septiembre 2026), la conexión a la API externa de inflación y el simulador de costo mensual con descarga en Excel."*
3. **Seguridad y escalabilidad:** *"El acceso está protegido con login por rol, aislamiento de datos por sesión y verificación de integridad SHA-256, listo para evolucionar a base de datos multiempresa en la nube."*