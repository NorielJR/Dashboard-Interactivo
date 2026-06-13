import streamlit as st
import numpy as np
import plotly.graph_objects as go

# Configuración inicial de la página web
st.set_page_config(page_title="Auditoría Avanzada de ROA", layout="wide")

st.title("📊 Control de Gestión Avanzado: Optimización y Sensibilidad No Lineal del ROA")
st.write("Análisis predictivo de rentabilidad desglosando la estructura de costos y rendimientos decrecientes de inversión.")

# --- VALORES FINANCIEROS BASE E INSTITUCIONALES ---
A_0 = 1000000.0  # Activos Iniciales
C_f = 200000.0   # Costos Fijos
beta = 45000.0   # Factor de elasticidad/rendimiento de la inversión en activos

# --- BARRA LATERAL: CONTROLES DE ESCENARIOS (SLIDERS) ---
st.sidebar.header("🎛️ Variables Operativas y de Inversión")

# Sliders para las variables independientes del nuevo modelo
I = st.sidebar.slider("Ingresos Totales proyectados ($I)", 400000, 800000, 600000, step=10000)
C_v = st.sidebar.slider("Costos Variables operativos ($C_v)", 150000, 400000, 250000, step=5000)
X = st.sidebar.slider("Inversión en Nuevos Activos ($X)", 1000, 300000, 50000, step=5000)

# --- DEFINICIÓN FORMAL DE LA FUNCIÓN MATEMÁTICA MULTIVARIABLE ---
def calcular_roa(ingresos, costos_var, inversion_activos):
    # Función no lineal: U = I - Cv - Cf + beneficio_logarítmico_de_inversión
    utilidad = ingresos - costos_var - C_f + (beta * np.log(inversion_activos + 1))
    activos_totales = A_0 + inversion_activos
    return utilidad / activos_totales

# Calcular ROA en el punto actual seleccionado por el usuario
roa_actual = calcular_roa(I, C_v, X)

# --- CÁLCULO NUMÉRICO DE DERIVADAS PARCIALES (GRADIENTE ∇ROA) ---
h = 0.01  # Diferencial infinitesimal de control
dROA_dI = (calcular_roa(I + h, C_v, X) - calcular_roa(I - h, C_v, X)) / (2 * h)
dROA_dCv = (calcular_roa(I, C_v + h, X) - calcular_roa(I, C_v - h, X)) / (2 * h)
dROA_dX = (calcular_roa(I, C_v, X + h) - calcular_roa(I, C_v, X - h)) / (2 * h)

# --- SIMULACIÓN DE UN EVENTO AUDITABLE (SENSIBILIDAD) ---
st.sidebar.subheader("⚡ Simulación de Choque Financiero (Diferenciales)")
dI_shk = st.sidebar.slider("Variación imprevista en Ingresos (dI)", -30000, 30000, 0, step=5000)
dCv_shk = st.sidebar.slider("Variación imprevista en Costos Var. (dCv)", -20000, 20000, 0, step=2000)
dX_shk = st.sidebar.slider("Variación imprevista en Inversión (dX)", -10000, 10000, 0, step=1000)

# ROA Real tras el choque financiero
roa_con_choque_real = calcular_roa(I + dI_shk, C_v + dCv_shk, X + dX_shk)

# ROA Estimado usando el Diferencial Total (Aproximación Lineal del hiperplano tangente)
diferencial_total = (dROA_dI * dI_shk) + (dROA_dCv * dCv_shk) + (dROA_dX * dX_shk)
roa_analitico_proyectado = roa_actual + diferencial_total

# --- DESPLIEGUE DE INDICADORES EN PANTALLA ---
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="ROA Base Configurado", value=f"{roa_actual * 100:.2f} %")
with col2:
    st.metric(label="ROA Post-Choque (Valor Real)", value=f"{roa_con_choque_real * 100:.2f} %", 
              delta=f"{(roa_con_choque_real - roa_actual)*100:.2f} %")
with col3:
    st.metric(label="Predicción por Diferencial Total", value=f"{roa_analitico_proyectado * 100:.2f} %",
              help="Calculado linealmente con el vector gradiente en el espacio multidimensional.")

# --- CONSTRUCCIÓN DE LA FIGURA 3D (SUPERFICIE DE CONTROL DE INVERSIÓN) ---
st.subheader("📐 Comportamiento No Lineal del ROA respecto a los Costos y la Inversión")

# Para graficar en 3D fijamos los ingresos (I) y variamos Costos Variables (Cv) e Inversión (X)
cv_space = np.linspace(150000, 400000, 40)
x_space = np.linspace(1000, 300000, 40)
Cv_grid, X_grid = np.meshgrid(cv_space, x_space)
ROA_grid = calcular_roa(I, Cv_grid, X_grid)

fig = go.Figure()

# Graficar la superficie curvada de la función de rendimiento
fig.add_trace(go.Surface(
    x=Cv_grid, y=X_grid, z=ROA_grid * 100,
    colorscale="Plasma",
    opacity=0.85,
    name="Superficie ROA"
))

# Punto de control dinámico
fig.add_trace(go.Scatter3d(
    x=[C_v + dCv_shk], y=[X + dX_shk], z=[roa_con_choque_real * 100],
    mode="markers",
    marker=dict(size=9, color="cyan", symbol="diamond", line=dict(color="black", width=2)),
    name="Escenario Simulado"
))

fig.update_layout(
    scene=dict(
        xaxis_title="Costos Variables ($)",
        yaxis_title="Nuevos Activos ($)",
        zaxis_title="ROA (%)"
    ),
    margin=dict(l=0, r=0, b=0, t=30),
    height=600
)

st.plotly_chart(fig, use_container_width=True)

# --- REPORTE TÉCNICO DE AUDITORÍA CUALITATIVA Y CUANTITATIVA ---
st.subheader("🔍 Evaluación del Comportamiento Multivariable (Análisis Contable)")
st.markdown(f"""
* **Vector Gradiente de Rendimiento:** $\\nabla ROA = \\left({dROA_dI:,.2e},\\ {dROA_dCv:,.2e},\\ {dROA_dX:,.2e}\\right)$.
* **Análisis de la Inversión Fija ($X$):** La derivada parcial respecto a la inversión actual es **{dROA_dX:,.2e}**. Si este valor es positivo, la organización se encuentra en una fase de crecimiento eficiente donde la ganancia logarítmica supera el costo del incremento de activos. Si es negativo, indica un escenario de **subutilización de la capacidad instalada**, un hallazgo crítico para el informe de auditoría.
* **Margen de Error de la Aproximación Lineal:** La diferencia absoluta entre el recálculo real y el diferencial total es de apenas **{abs(roa_con_choque_real - roa_analitico_proyectado)*100:.5f} puntos porcentuales**, ratificando la robustez conceptual del uso del plano tangente para el control presupuestario continuo.
""")
