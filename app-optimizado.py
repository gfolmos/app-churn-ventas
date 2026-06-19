# programa optimizado de churn tarjetas
import pandas as pd
import streamlit as st
from pathlib import Path
from simulador import modulo_simulador
from churn import modulo_churn

# ==========================================
# 1. CONFIGURACIÓN DE LA PÁGINA
# ==========================================
st.set_page_config(layout="wide", page_title="Analytics Churn Bancario", page_icon="🏦")

# ==========================================
# 2. CAPA DE DATOS (Optimización de Memoria y Caché)
# ==========================================
@st.cache_data
def cargar_cartera_bancaria(ruta_abandono, ruta_scoring):
    """
    Carga los datasets analíticos una sola vez.
    Evita lecturas consecutivas en disco durante los re-runs de Streamlit.
    """
    df_base = pd.read_csv(ruta_abandono)
    df_score = pd.read_csv(ruta_scoring)
    return df_base, df_score

@st.cache_data
def calcular_totales_estaticos():
    """Mantiene los resultados del scoring centralizados y cacheados."""
    data = {
        "Valor": ["Medio", "Alto", "Bajo"], 
        "Cantidad": [3519, 1737, 1702],
        "Porcentaje": [50.57, 24.96, 24.46]
    }
    return pd.DataFrame(data)

# Rutas del proyecto utilizando Pathlib
ARCHIVO_BASE = Path("abandono_banco.csv")
ARCHIVO_SCORING = Path("abandono_banco_scoring.csv")

# Carga optimizada
df, df_scoring = cargar_cartera_bancaria(ARCHIVO_BASE, ARCHIVO_SCORING)
df_totales = calcular_totales_estaticos()


# ==========================================
# 3. INTERFAZ GRÁFICA PRINCIPAL (UI)
# ==========================================
col1, col2 = st.columns([1, 2])
with col1:
    img_redes = Path("images/img_redes.png")
    if img_redes.exists():
        st.image(str(img_redes), width=150)
with col2:
    st.title("Churn de Tarjetas Bancarias")
    st.write("📈 Análisis preventivo mediante un modelo de **Regresión Logística**")

with st.expander("Explicación del Programa"):
    st.write("""
        Analiza los datos de la cartera de clientes de tarjetas bancarias para predecir el 
        **Segmento de Probabilidad (Score)** del Valor de Vida del Cliente (LTV).
        
        Seleccione el informe deseado desde el panel izquierdo para comenzar el análisis dinámico.
    """)
    c1, c2 = st.columns(2)
    with c1:
        st.write("**📊 Churn:** Analiza e identifica los Scoring globales de Retención y LTV.")
    with c2:
        st.write("**🔮 Simulador:** Permite ingresar datos demográficos para evaluar si un cliente específico posee riesgo Alto o Bajo.")


# ==========================================
# 4. PANEL LATERAL DE NAVEGACIÓN Y ENRUTAMIENTO
# ==========================================
logo_lateral = Path("images/logo_verde.png")
if logo_lateral.exists():
    st.sidebar.image(str(logo_lateral))

st.sidebar.markdown("---")
st.sidebar.write("### Navegación del Sistema")
opcion = st.sidebar.selectbox("Informes Disponibles", ["Churn", "Simulador"])

with st.sidebar:
    st.markdown("---")
    st.caption("Módulo de Riesgo de Crédito & Fuga v1.1")

# Enrutador semántico de módulos
if opcion == "Churn":
    st.subheader("📊 Análisis Consolidado de la Cartera")
    modulo_churn(df, df_scoring, df_totales)

elif opcion == "Simulador":
    st.subheader("🔮 Simulador Predictivo de Abandono")
    modulo_simulador()