import streamlit as st
import numpy as np
import plotly.graph_objects as go

# Configuración inicial de la página
st.set_page_config(page_title="Auditoría de Sensibilidad - ROA", layout="wide")

st.title("📊 Control de Gestión: Análisis de Sensibilidad Multivariable del ROA")
st.write("Planificación y simulación matemática para la evaluación del rendimiento institucional.")

# --- BARRA LATERAL: CONTROLES (SLIDERS) ---
st.sidebar.header("🎛️ Parámetros de Simulación Financiera")

# Valores Base
U_base = 150000.0
A_base = 1000000.0
ROA_base = U_base / A_base

st.sidebar.subheader("Variaciones Simultáneas (dI)")
# Sliders para alterar los valores
dU = st.sidebar.slider("Variación en Utilidad Neta ($dU)", -50000, 50000, 0, step=2500)
dA = st.sidebar.slider("Variación en Activos Totales ($dA)", -200000, 300000, 0, step=10000)

# Nuevos Valores Calculados
U_nuevo = U_base + dU
A_nuevo = A_base + dA

# --- CÁLCULOS MATEMÁTICOS (CÁLCULO MULTIVARIABLE) ---
# 1. Derivadas parciales evaluadas en el punto base
dROA_dU = 1 / A_base
dROA_dA = -U_base / (A_base ** 2)

# 2. Diferencial Total (Aproximación Lineal del Plano Tangente)
diferencial_total = (dROA_dU * dU) + (dROA_dA * dA)
ROA_aproximado = ROA_base + diferencial_total

# 3. ROA Real (Valor exacto de la función en el nuevo punto)
ROA_real = U_nuevo / A_nuevo
error_aproximacion = abs(ROA_real - ROA_aproximado)

# --- PANEL DE MÉTRICAS ---
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="ROA Base (Punto Inicial)", value=f"{ROA_base * 100:.2f} %")
with col2:
    st.metric(label="ROA Proyectado (Real)", value=f"{ROA_real * 100:.2f} %", 
              delta=f"{(ROA_real - ROA_base)*100:.2f} %")
with col3:
    st.metric(label="Aproximación por Diferencial Total", value=f"{ROA_aproximado * 100:.2f} %",
              help="Calculado usando las derivadas parciales del plano tangente.")

# --- GRÁFICO 3D INTERACTIVO (SURFACE & POINT) ---
st.subheader("📈 Representación Gráfica 3D: Superficie del ROA y Punto de Auditoría")

# Crear malla de puntos para la superficie alrededor del punto base
u_space = np.linspace(100000, 200000, 30)
a_space = np.linspace(700000, 1300000, 30)
U_grid, A_grid = np.meshgrid(u_space, a_space)
ROA_grid = U_grid / A_grid

# Construcción de la figura con Plotly
fig = go.Figure()

# 1. Añadir la superficie de la función objetivo
fig.add_trace(go.Surface(
    x=U_grid, y=A_grid, z=ROA_grid * 100,
    colorscale="Viridis",
    opacity=0.8,
    name="Superficie ROA (%)"
))

# 2. Añadir el punto operativo actual/nuevo tras las variaciones
fig.add_trace(go.Scatter3d(
    x=[U_nuevo], y=[A_nuevo], z=[ROA_real * 100],
    mode="markers",
    marker=dict(size=8, color="red", symbol="diamond"),
    name="Punto Simulado"
))

# Configuración de etiquetas de los ejes correspondientes a R^3
fig.update_layout(
    scene=dict(
        xaxis_title="Utilidad Neta ($)",
        yaxis_title="Activos Totales ($)",
        zaxis_title="ROA (%)"
    ),
    margin=dict(l=0, r=0, b=0, t=40),
    height=550
)

st.plotly_chart(fig, use_container_width=True)

# --- ANÁLISIS DE CONTROL INTERNO ---
st.subheader("🔍 Reporte Técnico de Auditoría")
st.markdown(f"""
* **Gradiente de Sensibilidad:** El vector gradiente $\\nabla ROA$ calculado en el punto de operación es $\\left({dROA_dU:,.2e},\\ {dROA_dA:,.2e}\\right)$. Esto demuestra que el ROA es sustancialmente más sensible de forma porcentual a contracciones de la eficiencia operativa (cambios en $U$) que a expansiones de la infraestructura (cambios en $A$).
* **Confiabilidad del Modelo Lineal:** Al desplazarse de los valores históricos, el error matemático de la aproximación lineal frente al recálculo directo es de apenas **{error_aproximacion * 100:.4f} puntos porcentuales**. Esto valida que el uso de diferenciales es una métrica predictiva excelente para el control presupuestario de corto plazo.
""")
