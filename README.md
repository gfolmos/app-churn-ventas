# 📈 Plataforma Predictiva de Ventas y Análisis de ROI

Una aplicación web interactiva diseñada para la toma de decisiones gerenciales y comerciales. Utilizando modelos analíticos avanzados y algoritmos de series temporales, la plataforma procesa datos históricos de ventas para proyectar escenarios futuros y evaluar la salud financiera de las estrategias de marketing.

## 🚀 Características Principales

* **Pronóstico de Ventas Inteligente:** Implementación del modelo analítico **Holt-Winters (Exponential Smoothing)** con componentes aditivos de tendencia y estacionalidad de 12 meses, ideal para proyectar el comportamiento comercial del año 2026.
* **Análisis Avanzado de ROI:** Módulo financiero integrado que calcula el Retorno de Inversión (*ROI*) de marketing y la utilidad neta basándose en el Costo de Adquisición de Clientes (*CAC*).
* **Métricas de Churn Comercial:** Identificación y visualización de la tasa de deserción de clientes e impactos en el rendimiento de ventas.
* **Panel Interactivo Avanzado:** Interfaz web moderna construida con Streamlit, estructurada con menús colapsables (`st.expander`), vistas previas de datos en tiempo real y componentes visuales dinámicos alimentados por `Matplotlib` y `Plotly`.

## 📂 Estructura del Proyecto

El repositorio mantiene una arquitectura limpia y modular separando la lógica de negocio de la capa de presentación:

```text
├── /images                # Recursos gráficos, logotipos corporativos e iconos
├── app.py                 # Aplicación principal y orquestador de la interfaz de usuario (Streamlit)
├── funciones.py           # Capa de lógica: generación de gráficos (Matplotlib/Plotly) y cálculos
├── requirements.txt       # Declaración de dependencias y librerías del proyecto
└── ventas_data.xlsx       # Base de datos histórica (Ventas, CAC, Fechas)
```
🛠️ Requisitos Previos e Instalación
Sigue estos pasos para configurar tu entorno local de desarrollo. Se requiere Python 3.9 o superior instalado en el sistema.

1. Clonar el repositorio
Bash
git clone [https://github.com/tu-usuario/tu-repositorio.git](https://github.com/tu-usuario/tu-repositorio.git)
cd tu-repositorio
2. Crear y activar un entorno virtual
Se recomienda el uso de entornos virtuales para evitar conflictos entre dependencias globales de tu sistema.

pip install --upgrade pip
pip install -r requirements.txt

💡 Nota: El archivo requirements.txt incluye librerías clave como streamlit, pandas, openpyxl (para leer archivos .xlsx), matplotlib, plotly y statsmodels.

💻 Ejecución de la Aplicación
Para desplegar el servidor local de Streamlit y visualizar la plataforma en tu navegador, ejecuta el comando principal:

Bash
streamlit run app.py
Una vez ejecutado, la aplicación se abrirá de forma automática en tu navegador web predeterminado en la dirección local: http://localhost:8501.

📊 Módulos Disponibles en el Panel Lateral
* Prospección: Visualización detallada que contrasta el histórico 2023-2025 frente a la proyección automatizada del 2026.
* Ventas Vs ROI: Reporte analítico con tablas de impacto gerencial para evaluar la eficiencia de la inversión en marketing.
* Churn Ventas: Gráficos dinámicos e interactivos de la pérdida de clientes y rendimiento comercial.
