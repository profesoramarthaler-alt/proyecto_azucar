import io
import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="SugarAnalytics — Demo Inversores", page_icon="📈", layout="wide")

st.title("SugarAnalytics — Monitoreo y Proyección del Precio del Azúcar")
st.caption("Caso de estudio: Azúcar blanco común (1 kg) en Argentina • Datos históricos INDEC y proyección macroeconómica")

# 1. Serie histórica real del proyecto (Mayo - Septiembre 2026)
df_historico = pd.DataFrame({
    "Período": ["Mayo 2026", "Junio 2026", "Julio 2026", "Agosto 2026", "Septiembre 2026"],
    "Precio_Promedio_ARS": [1520.00, 1550.00, 1570.00, 1585.00, 1598.00],
    "Variacion_Mensual_Pct": [None, 1.97, 1.29, 0.96, 0.82],
})

col_izq, col_der = st.columns([1.35, 1])

with col_izq:
    st.subheader("1. Evolución Histórica (INDEC)")
    st.image(
        "evolucion_precio_azucar.png",
        caption="Evolución del Precio Promedio del Azúcar (Mayo - Septiembre 2026)",
        use_container_width=True,
    )

with col_der:
    st.subheader("2. Serie y Variaciones Mensuales")
    st.dataframe(df_historico, use_container_width=True, hide_index=True)
    var_total = ((1598.00 - 1520.00) / 1520.00) * 100
    st.metric(
        label="Variación acumulada (May–Sep 2026)",
        value=f"+${1598.00 - 1520.00:,.2f} ARS",
        delta=f"+{var_total:.2f}%",
    )

st.divider()
st.subheader("3. Simulador de Costos e Impacto por Inflación (Proyección 2027)")
st.write("Ajustá los parámetros de compra para proyectar mes a mes desde enero de 2027:")

c1, c2, c3, c4 = st.columns(4)
with c1:
    precio_base = st.number_input("Precio base ($ ARS / kg)", min_value=100.0, value=1598.00, step=10.0)
with c2:
    kilos_mes = st.number_input("Consumo mensual (kg)", min_value=100, value=5000, step=500)
with c3:
    meses_proy = st.slider("Meses a proyectar (desde Ene 2027)", min_value=1, max_value=12, value=6)
with c4:
    ajuste_escenario = st.number_input("Ajuste escenario (puntos %)", min_value=-5.0, max_value=10.0, value=0.0, step=0.5)

if st.button("Calcular Proyección y Costos", type="primary"):
    url = "https://api.argentinadatos.com/v1/finanzas/indices/inflacion"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            datos = response.json()
            df_api = pd.DataFrame(datos)

            if df_api.empty or "valor" not in df_api.columns:
                st.warning("La API devolvió una respuesta vacía o sin columna de inflación.")
            else:
                # Tomamos la última inflación mensual registrada en la API como tasa base de proyección
                ultimo_dato = df_api.iloc[-1]
                inf_base = float(ultimo_dato["valor"])
                fecha_ultimo_dato = ultimo_dato.get("fecha", "último registro")
                inf_ajustada = max(-99.0, inf_base + ajuste_escenario)

                # Fechas proyectadas exactas a partir de enero de 2027
                fechas_futuras = pd.date_range(start="2027-01-01", periods=meses_proy, freq="MS")
                costo_inicial_mes = precio_base * kilos_mes

                filas = []
                precio_actual = precio_base

                for fecha_dt in fechas_futuras:
                    precio_actual = precio_actual * (1 + inf_ajustada / 100.0)
                    costo_mes = precio_actual * kilos_mes
                    diferencia_mes = costo_mes - costo_inicial_mes

                    filas.append({
                        "Mes_Proyectado": fecha_dt.strftime("%Y-%m"),
                        "Base_API_Fecha": fecha_ultimo_dato,
                        "Inflacion_API_Pct": round(inf_base, 2),
                        "Inflacion_Escenario_Pct": round(inf_ajustada, 2),
                        "Precio_Proyectado_ARS_Kg": round(precio_actual, 2),
                        "Costo_Mensual_ARS": round(costo_mes, 2),
                        "Diferencia_Vs_Base_ARS": round(diferencia_mes, 2),
                    })

                df_resultado = pd.DataFrame(filas)
                ultimo_costo = df_resultado["Costo_Mensual_ARS"].iloc[-1]
                diferencia_final = ultimo_costo - costo_inicial_mes
                fecha_fin_proy = df_resultado["Mes_Proyectado"].iloc[-1]

                m1, m2, m3 = st.columns(3)
                m1.metric("Costo mensual inicial", f"${costo_inicial_mes:,.2f} ARS")
                m2.metric(f"Costo proyectado ({fecha_fin_proy})", f"${ultimo_costo:,.2f} ARS")
                m3.metric("Diferencia mensual vs. base", f"${diferencia_final:+,.2f} ARS")

                st.dataframe(df_resultado, use_container_width=True, hide_index=True)

                st.line_chart(
                    df_resultado.set_index("Mes_Proyectado")[["Precio_Proyectado_ARS_Kg"]],
                    use_container_width=True,
                )

                buffer = io.BytesIO()
                with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
                    df_historico.to_excel(writer, index=False, sheet_name="Historico_INDEC")
                    df_resultado.to_excel(writer, index=False, sheet_name="Proyeccion_2027")

                st.download_button(
                    label="📥 Descargar simulación 2027 en Excel (.xlsx)",
                    data=buffer.getvalue(),
                    file_name="simulacion_sugar_analytics_2027.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
        else:
            st.error(f"No se pudo consultar la API de inflación (código {response.status_code}).")
    except Exception as e:
        st.error(f"Error de conexión al consultar la API: {e}")