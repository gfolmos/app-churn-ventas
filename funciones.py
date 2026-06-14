# Funciones
# Autor: Gerardo Figueroa
# Fecha: 05/06/26
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# grafica prospeccion
def grafica_prospeccion(df,pronostico_2026):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df.index, df['Ventas_Brutas'], label='Histórico Real', marker='o')
    ax.plot(pd.date_range(start=df.index[-1], periods=13, freq='MS')[1:], 
        pronostico_2026, label='Pronóstico 2026', linestyle='--', color='red', marker='s')
    ax.set_title('Análisis de Tendencia y Prospección de Ventas 2026')
    ax.set_xlabel('Fecha')
    ax.set_ylabel('Ingresos (USD)')
    ax.legend()
    ax.grid(True)
    return fig
    
# grafica roi
def grafica_roi(df):
    fig, ax1 = plt.subplots(figsize=(12, 6))
    ax2 = ax1.twinx()
    ax1.bar(df.index, df['Ventas_Brutas'], color='skyblue', alpha=0.6, label='Ventas Brutas', width=20)
    ax2.plot(df.index, df['ROI_Marketing_%'], color='darkgreen', marker='o', label='ROI %')

    ax1.set_xlabel('Fecha')
    ax1.set_ylabel('Ventas (USD)', color='blue')
    ax2.set_ylabel('ROI de Marketing (%)', color='darkgreen')
    plt.title('Crecimiento de Ventas vs. Eficiencia de la Inversión (ROI)')
    return fig


# grafica analisis de churn
def grafica_churn(df):
    # Multiplicamos por 100 para visualizar el Churn en porcentaje entero
    df['Churn_Rate_Pct'] = df['Churn_Rate'] * 100
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(
    go.Bar(x=df['Fecha'], y=df['Ventas_Brutas'], name="Ventas Brutas ($)", marker_color='#2b5c8f', opacity=0.75),
    secondary_y=False,
    )
    fig.add_trace(
    go.Scatter(x=df['Fecha'], y=df['CAC'], name="CAC ($)", mode='lines+markers', line=dict(color='#e67e22', width=2)),
    secondary_y=False,
    )
    fig.add_trace(
    go.Scatter(x=df['Fecha'], y=df['Clientes_Nuevos'], name="Clientes Nuevos", mode='lines+markers', line=dict(color='#2ecc71', width=2)),
    secondary_y=False,
    )
    fig.add_trace(
    go.Scatter(x=df['Fecha'], y=df['Churn_Rate_Pct'], name="Churn Rate (%)", mode='lines+markers', line=dict(color='#e74c3c', width=3, dash='dash')),
    secondary_y=True,
    )
    # Configuración de diseño
    fig.update_layout(
    title=dict(
        text="<b>Análisis Avanzado de Churn y Rendimiento Comercial</b><br><sup>Relación entre Ventas, CAC, Nuevos Clientes y Tasa de Cancelación</sup>",
        font=dict(size=18)
    ),
    xaxis=dict(
        title="Línea de Tiempo",
        rangeselector=dict(
            buttons=list([
                dict(count=6, label="6M", step="month", stepmode="backward"),
                dict(count=1, label="1A", step="year", stepmode="backward"),
                dict(step="all", label="Todo")
            ])
        ),
        type="date"
    ),
    yaxis=dict(
        title="Métricas Financieras y de Volumen (USD / Cantidad)",
        side="left"
    ),
    yaxis2=dict(
        title="Churn Rate (%)",
        side="right",
        overlaying="y",
        tickformat=".1f",
        range=[0, df['Churn_Rate_Pct'].max() * 1.3]
    ),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    hovermode="x unified",
    template="plotly_white"
    )
    #st.plotly_chart(fig, use_container_width=True)
    return fig

def grafica_proyeccion(pronostico_df):
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(
    pronostico_df["Mes"],
    pronostico_df["Ventas"],
    marker="o",
    color="#1f77b4",
    linewidth=2.5,
    markersize=7,
    label="Ventas Proyectadas",
    )
    ax.fill_between(
    pronostico_df["Mes"], pronostico_df["Ventas"], color="#1f77b4", alpha=0.1
    )
    ax.set_title(
    "Proyección de Ventas - Año 2026",
    fontsize=16,
    fontweight="bold",
    pad=20,
    color="#333333",
    )
    ax.set_xlabel("Mes", fontsize=12, labelpad=10, color="#555555")
    ax.set_ylabel("Ventas ($)", fontsize=12, labelpad=10, color="#555555")
    ax.yaxis.set_major_formatter("{x:,.0f}")
    ax.set_xticks(pronostico_df["Mes"])
    ax.set_xticklabels(pronostico_df["Mes"].dt.strftime("%b"), rotation=0)
    fig.tight_layout()
    # st.pyplot(fig)
    return fig

# Explicacion del analisis ejecutivo
def resultado_prospeccion():
    st.write("""
            ***Análisis Ejecutivo Breve (Takeaways)*** \n
            El comportamiento histórico y proyectado de las ventas muestra un ciclo de crecimiento inicial seguido de una desaceleración consecutiva. Tras un pico en 2024, el negocio enfrenta una tendencia a la baja que se extiende hacia la proyección de 2026. \n
            El Pico de 2024: El año 2024 cerró como el mejor ejercicio del periodo con un crecimiento del 5.0% respecto a 2023, consolidando el punto máximo de ingresos.
            La Caída de 2025: Se registró una contracción severa del 10.0% en las ventas. Este es el punto de quiebre donde se pierde el impulso del año anterior y se cae incluso por debajo del nivel de 2023.
            Proyección 2026: La estimación para 2026 asume que la tendencia negativa continuará, aunque con una desaceleración menor (-6.8%). De cumplirse, el negocio habrá acumulado una pérdida del 16.1% de sus ingresos en dos años (comparado con el pico de 2024). \n	
            ***Recomendaciones Estratégicas*** \n
            Enfoque Conservador: Justificar que 2026 es un año de estabilización/depuración del mercado tras la caída de 2025.
            Enfoque Comercial: Utilizar esta proyección como el "escenario inercial" (lo que pasará si no hacemos nada) para justificar la necesidad de una nueva estrategia comercial que revierta la tendencia.
            """)

def resultado_roi():
    st.write("""
            ***Análisis Ejecutivo Breve (Takeaways)*** \n
            El análisis del periodo 2023-2025 revela una correlación directa y rígida entre el volumen de Ventas Brutas, el Costo de Adquisición de Clientes (CAC) y la Utilidad Neta de Marketing. A pesar de las fluctuaciones en el volumen de ventas (pico en 2024 y caída en 2025), la eficiencia de la inversión (ROI) se mantuvo matemáticamente estática en un ~400.8%. \n 
            ***Recomendaciones Estratégicas*** \n
            Eficiencia Invariable (La Paradoja del ROI): Normalmente, al aumentar la inversión o enfrentar contracciones de mercado, el ROI fluctúa debido a rendimientos decrecientes o ineficiencias operativas. En este modelo, cada dólar invertido en CAC generó sistemáticamente $4.01 de utilidad neta de marketing, independientemente del contexto macroeconómico de 2025.
            Según las ventas es el presupuesto de marketing demuestra disciplina fiscal, pero se sugiere activar el marketing para evitar las caídas en venta.
            """)    
    
def resultado_churn():
    st.write("""
            ***Análisis Ejecutivo Breve (Takeaways)*** \n
            El rendimiento comercial del periodo muestra una elasticidad perfecta respecto a la inversión. Sin embargo, el comportamiento de los datos revela que el Churn está completamente oculto o indexado dentro de las métricas de captación (CAC). La caída de ventas del 10% en 2025 no se debió a una pérdida de eficiencia comercial, sino a una reducción deliberada o sistemática del presupuesto de adquisición.
            En un negocio saludable, si las ventas caen un 10% (2025) pero el ROI y la eficiencia comercial se mantienen intactos, el problema no es que los clientes se estén yendo más rápido (Churn alto), sino que se cerró el grifo de la adquisición:
            En 2025 se invirtieron 17,270 menos en CAC que en 2024.
            Debido a la eficiencia fija de 7.17x, esa reducción de presupuesto explica matemáticamente el 100% de la caída en ventas ($123,795 menos). \n
            ***Recomendaciones Estratégicas*** \n
            Comercialmente, el negocio es una máquina bien aceitada: si le metes 1 dólar, te devuelve 7.17 en ventas. El mensaje para la dirección debe ser: "El rendimiento comercial no ha caído; lo que cayó fue la inversión. Si queremos frenar el declive, no debemos optimizar el proceso comercial, debemos reactivar el presupuesto de adquisición."
            """)        