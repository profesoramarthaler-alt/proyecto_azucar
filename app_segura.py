import io
import hashlib
from datetime import datetime
import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="SugarAnalytics — Plataforma Integral", page_icon="📈", layout="wide")


def hash_clave(clave: str) -> str:
    return hashlib.sha256(clave.encode("utf-8")).hexdigest()


# Base de usuarios con contraseñas encriptadas (SHA-256)
USUARIOS = {
    "eugenia": {
        "nombre": "Eugenia Marthaler (Administradora / Autora)",
        "rol": "Admin",
        "clave_hash": hash_clave("Eugenia2026*"),
    },
    "inversor": {
        "nombre": "Panel Inversores / Evaluación",
        "rol": "Inversor",
        "clave_hash": hash_clave("Inversor2026*"),
    },
    "empresa_a": {
        "nombre": "Planta Alimentos del Sur",
        "rol": "Cliente",
        "clave_hash": hash_clave("Cliente2026*"),
    },
}

# Catálogo de insumos de referencia (el azúcar es el caso principal)
INSUMOS_BASE = {
    "Azúcar blanco común (1 kg)": {"precio_ref": 1598.00, "unidad": "kg"},
    "Harina de trigo 000 (1 kg)": {"precio_ref": 1150.00, "unidad": "kg"},
    "Aceite de girasol (1 L)": {"precio_ref": 2450.00, "unidad": "litros"},
}

ESCENARIOS = {
    "Base (última inflación API)": 0.0,
    "Conservador (-0,5 puntos %)": -0.5,
    "Tensionado (+1,0 punto %)": 1.0,
}

if "logueado" not in st.session_state:
    st.session_state["logueado"] = False
    st.session_state["usuario"] = None
    st.session_state["cuenta"] = None
    st.session_state["rol"] = None
    st.session_state["hora_ingreso"] = None


def login():
    st.title("🔐 SugarAnalytics — Acceso Seguro")
    st.write("Ingresá con tu usuario y contraseña para acceder al sistema de monitoreo y proyección.")

    with st.form("form_login"):
        user = st.text_input("Usuario").strip()
        password = st.text_input("Contraseña", type="password")
        entrar = st.form_submit_button("Ingresar", type="primary")

        if entrar:
            info = USUARIOS.get(user)
            if info and info["clave_hash"] == hash_clave(password):
                st.session_state["logueado"] = True
                st.session_state["usuario"] = user
                st.session_state["cuenta"] = info["nombre"]
                st.session_state["rol"] = info["rol"]
                st.session_state["hora_ingreso"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                st.rerun()
            else:
                st.error("Usuario o contraseña incorrectos.")

    with st.expander("Credenciales habilitadas para presentación"):
        st.write("- **Tu usuario (Admin):** `eugenia` / `Eugenia2026*`")
        st.write("- **Evaluación / Inversores:** `inversor` / `Inversor2026*`")
        st.write("- **Cliente Empresa:** `empresa_a` / `Cliente2026*`")


if not st.session_state["logueado"]:
    login()
    st.stop()

# --- BARRA LATERAL ---
with st.sidebar:
    st.success(f"Bienvenido/a:\n**{st.session_state['cuenta']}**")
    st.caption(f"Rol: {st.session_state['rol']} (`{st.session_state['usuario']}`)")
    st.caption(f"Ingreso: {st.session_state['hora_ingreso']}")
    st.divider()
    st.info(
        "🔒 **Resguardo y Normativa:**\n"
        "- Contraseñas protegidas con SHA-256 (Res. AAIP 47/2018).\n"
        "- Datos privados aislados en memoria volátil de sesión (Ley 25.326)."
    )
    if st.button("Cerrar sesión"):
        for k in ["logueado", "usuario", "cuenta", "rol", "hora_ingreso", "df_privado"]:
            st.session_state.pop(k, None)
        st.rerun()

# --- PANEL PRINCIPAL ---
st.title("SugarAnalytics — Monitoreo y Proyección de Insumos Alimenticios")
st.caption("Caso principal: Azúcar blanco común (1 kg) en Argentina • Datos históricos INDEC y proyección macroeconómica")

df_historico = pd.DataFrame({
    "Período": ["Mayo 2026", "Junio 2026", "Julio 2026", "Agosto 2026", "Septiembre 2026"],
    "Precio_Promedio_ARS": [1520.00, 1550.00, 1570.00, 1585.00, 1598.00],
    "Variacion_Mensual_Pct": [None, 1.97, 1.29, 0.96, 0.82],
})

col_izq, col_der = st.columns([1.35, 1])

with col_izq:
    st.subheader("1. Evolución Histórica del Azúcar (INDEC)")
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
st.subheader("3. Carga Privada de Datos del Cliente (Opcional)")
archivo_cliente = st.file_uploader(
    "Subí tu planilla de compras o costos (.xlsx o .csv) — aislada por sesión",
    type=["xlsx", "csv"],
)
if archivo_cliente is not None:
    df_subido = pd.read_csv(archivo_cliente) if archivo_cliente.name.endswith(".csv") else pd.read_excel(archivo_cliente)
    st.session_state["df_privado"] = df_subido

if "df_privado" in st.session_state:
    col_prev, col_limpiar = st.columns([4, 1])
    with col_prev:
        st.write("Vista previa de tu archivo privado en esta sesión:")
    with col_limpiar:
        if st.button("Quitar archivo"):
            st.session_state.pop("df_privado", None)
            st.rerun()
    st.dataframe(st.session_state["df_privado"].head(5), use_container_width=True)

st.divider()
st.subheader("4. Simulador Multi-Insumo e Impacto por Inflación (Proyección 2027)")
st.write("Seleccioná el insumo y ajustá los parámetros de compra para proyectar desde enero de 2027:")

insumo_elegido = st.selectbox("Insumo a simular", list(INSUMOS_BASE.keys()))
datos_insumo = INSUMOS_BASE[insumo_elegido]

c1, c2, c3, c4 = st.columns(4)
with c1:
    precio_base = st.number_input(
        f"Precio base ($ ARS / {datos_insumo['unidad']})",
        min_value=100.0,
        value=datos_insumo["precio_ref"],
        step=10.0,
    )
with c2:
    cantidad_mes = st.number_input(
        f"Consumo mensual ({datos_insumo['unidad']})",
        min_value=100,
        value=5000,
        step=500,
    )
with c3:
    meses_proy = st.slider("Meses a proyectar (desde Ene 2027)", min_value=1, max_value=12, value=6)
with c4:
    escenario_nombre = st.selectbox("Escenario macroeconómico", list(ESCENARIOS.keys()))
    ajuste_escenario = ESCENARIOS[escenario_nombre]

if st.button("Calcular Proyección y Costos", type="primary"):
    url = "https://api.argentinadatos.com/v1/finanzas/indices/inflacion"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            df_api = pd.DataFrame(response.json())
            if df_api.empty or "valor" not in df_api.columns:
                st.warning("La API devolvió una respuesta vacía.")
            else:
                ultimo_dato = df_api.iloc[-1]
                inf_base = float(ultimo_dato["valor"])
                fecha_ultimo_dato = ultimo_dato.get("fecha", "último registro")
                inf_ajustada = max(-99.0, inf_base + ajuste_escenario)

                fechas_futuras = pd.date_range(start="2027-01-01", periods=meses_proy, freq="MS")
                costo_inicial_mes = precio_base * cantidad_mes

                filas = []
                precio_actual = precio_base

                for fecha_dt in fechas_futuras:
                    precio_actual = precio_actual * (1 + inf_ajustada / 100.0)
                    costo_mes = precio_actual * cantidad_mes
                    diferencia_mes = costo_mes - costo_inicial_mes

                    filas.append({
                        "Insumo": insumo_elegido,
                        "Mes_Proyectado": fecha_dt.strftime("%Y-%m"),
                        "Base_API_Fecha": fecha_ultimo_dato,
                        "Inflacion_API_Pct": round(inf_base, 2),
                        "Inflacion_Escenario_Pct": round(inf_ajustada, 2),
                        "Precio_Proyectado_ARS": round(precio_actual, 2),
                        "Costo_Mensual_ARS": round(costo_mes, 2),
                        "Diferencia_Vs_Base_ARS": round(diferencia_mes, 2),
                    })

                df_resultado = pd.DataFrame(filas)
                ultimo_costo = df_resultado["Costo_Mensual_ARS"].iloc[-1]
                diferencia_final = ultimo_costo - costo_inicial_mes
                sobrecosto_acumulado = df_resultado["Diferencia_Vs_Base_ARS"].sum()
                fecha_fin_proy = df_resultado["Mes_Proyectado"].iloc[-1]

                m1, m2, m3, m4 = st.columns(4)
                m1.metric("Costo mensual inicial", f"${costo_inicial_mes:,.2f} ARS")
                m2.metric(f"Costo proyectado ({fecha_fin_proy})", f"${ultimo_costo:,.2f} ARS")
                m3.metric("Diferencia mensual final", f"${diferencia_final:+,.2f} ARS")
                m4.metric(f"Sobrecosto acumulado ({meses_proy} m)", f"${sobrecosto_acumulado:+,.2f} ARS")

                st.dataframe(df_resultado, use_container_width=True, hide_index=True)
                st.line_chart(
                    df_resultado.set_index("Mes_Proyectado")[["Precio_Proyectado_ARS"]],
                    use_container_width=True,
                )

                buffer = io.BytesIO()
                with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
                    df_historico.to_excel(writer, index=False, sheet_name="Historico_Azucar_INDEC")
                    df_resultado.to_excel(writer, index=False, sheet_name="Proyeccion_2027")

                st.download_button(
                    label="📥 Descargar simulación 2027 en Excel (.xlsx)",
                    data=buffer.getvalue(),
                    file_name=f"simulacion_{st.session_state['usuario']}_2027.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
        else:
            st.error(f"Error al consultar la API (código {response.status_code}).")
    except Exception as e:
        st.error(f"Error de conexión: {e}")