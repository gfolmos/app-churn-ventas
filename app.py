# Pronostico de ventas
# Autor: Gerardo Figueroa
# Fecha: 05/06/26
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from funciones import grafica_prospeccion, grafica_roi, grafica_churn, grafica_proyeccion, resultado_prospeccion, resultado_roi, resultado_churn

archivo_seleccionado = "ventas_data.xlsx" 
df = pd.read_excel(archivo_seleccionado)
df_seleccionado = df
df_seleccionado = df_seleccionado.reset_index(drop=True) #borra el indice que muestra

# ***************** manejo data frame ************************
# df['Fecha'] = pd.to_datetime(df['Fecha'])
df['Fecha'] = pd.to_datetime(df['Fecha'], dayfirst=True) #utiliza formato 01/12/24
#df.set_index('Fecha', inplace=True)
df.set_index('Fecha', inplace=True, drop=False) #no elimona la columna fecha

# *****Análisis de Tendencia Anual (Resample)
ventas_anuales = df['Ventas_Brutas'].resample('YE').sum()
print("Ventas por Año:\n", ventas_anuales)

# Creación del Pronóstico (Modelo Holt-Winters)
# Este modelo es ideal porque contempla tendencia y estacionalidad
modelo = ExponentialSmoothing(df['Ventas_Brutas'], 
                              trend='add', 
                              seasonal='add', 
                              seasonal_periods=12).fit()

# Pronóstico para los próximos 12 meses (Año 2026)
pronostico_2026 = modelo.forecast(12)
pronostico_df = pronostico_2026.to_frame(name='Ventas_Proyectadas')

# *******proyeccion 2026
# separa columna en 2 columnas
pronostico_df = pronostico_df.reset_index()
pronostico_df.columns = ["Mes", "Ventas"]
pronostico_df["Mes"] = pd.to_datetime(pronostico_df["Mes"])

# *****Calculo roi
# 1. Parámetros financieros ficticios
MARGEN_OPERATIVO_PORCENTAJE = 0.70  # El 70% queda tras costos de producción (COGS)

# 2. Cálculos de Rentabilidad
df['Utilidad_Bruta'] = df['Ventas_Brutas'] * MARGEN_OPERATIVO_PORCENTAJE
df['Utilidad_Neta_Marketing'] = df['Utilidad_Bruta'] - df['CAC']

# 3. Cálculo del ROI de Marketing (en porcentaje)
# Fórmula: (Utilidad neta de la inversión / Costo de la inversión) * 100
df['ROI_Marketing_%'] = (df['Utilidad_Neta_Marketing'] / df['CAC']) * 100

# 4. Resumen por año para impacto gerencial
resumen_anual = df.resample('YE').agg({
    'Ventas_Brutas': 'sum',
    'CAC': 'sum',
    'Utilidad_Neta_Marketing': 'sum',
    'ROI_Marketing_%': 'mean'
})
# resetea el incice para que la fecha este en una columna
resumen_anual= resumen_anual.reset_index()
resumen_anual['Fecha'] = resumen_anual['Fecha'].dt.strftime('%Y-%m-%d')
# *************Deficion pagina principal******************
col1, col2 = st.columns([1, 2])  # proporción: más espacio para el título
with col1:
    st.image("images/img_empresarial.png", width=150)
with col2:
    st.title("Pronostico de Ventas")
    st.write("Utiliza Exponential Smoothing para realizar la proyección de Ventas")
# Explicacion del programa
with st.expander("Explicación del Programa"):
    st.write("""
            Analiza los datos para predecir las ventas futuras utilizando "Exponential Smoothing" con la libreria "holtwinters"             
            Explora datos estadísticos sobre las ventas de una manera simple e interactiva con una visión general del negocio.
            Se muestra la información del dataframe y las gráficas seleccionandolas es posible abrir/cerrar pestaña.
            Selecciona el informe/gráfica del panel izquierdo para su análisis 
             """)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write("**Prospección:** Analiza los datos historicos de 2023-2025 y pronostica 2026.")
    with col2:
        st.write("**Ventas Vs ROI:** Analiza el crecimiento de ventas contra la eficiencia del la inversión(ROI).")
    with col3:
        st.write("**Churn Ventas:** Analiza los clientes que dejaron de comprar en su rendimiento comercial.")

with st.expander(f"Ver vista previa de {archivo_seleccionado}"):
    st.write(df_seleccionado)
#st.markdown("---")

#******************* fin programa ppal ***************************

# ******************Definicion panel lateral*************
st.sidebar.image("images/logo_verde.png") #, width=120)
opcion = st.sidebar.selectbox("Informes", ["Prospección", "Ventas Vs ROI", "Churn Ventas"])

#st.sidebar.header("Configuración")
with st.sidebar:
    #st.title("Panel Lateral")
    st.markdown("---")
    st.write("Generador de informes interactivo")
st.write(opcion)
if opcion == "Prospección":
    with st.expander("Ver grafica Prospección", expanded=True):
        fig = grafica_prospeccion(df,pronostico_2026)
        st.pyplot(fig)
        st.markdown("---")
        fig = grafica_proyeccion(pronostico_df)
        st.pyplot(fig)
    resultado_prospeccion()  
if opcion == "Ventas Vs ROI":
    with st.expander("Ver grafica ROI", expanded=True):
        fig = grafica_roi(df)
        st.pyplot(fig) 
        st.write(resumen_anual)
    resultado_roi()    
if opcion == "Churn Ventas":
    with st.expander("Ver grafica Churn", expanded=True):
        fig = grafica_churn(df)
        st.plotly_chart(fig, use_container_width=True)
        st.write(resumen_anual)
    resultado_churn()          
             
   
# *****************fin lateral ***********************

