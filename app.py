import streamlit as st
import numpy as np

st.title("Dashboard de Sensibilidad Financiera - Auditoría")

# Sliders en la barra lateral
st.sidebar.header("Variación de Costos (Parámetros)")
dx = st.sidebar.slider("Variación Costo RRHH ($x$)", -1000, 1000, 0)
dy = st.sidebar.slider("Variación Costo Materiales ($y$)", -1000, 1000, 0)

# Valores base
utilidad_base = 50000
# Derivadas parciales teóricas (ejemplo)
dU_dx = -1.2 
dU_dy = -1.5

# Cálculo del Diferencial Total (Aproximación lineal)
cambio_utilidad = (dU_dx * dx) + (dU_dy * dy)
nueva_utilidad = utilidad_base + cambio_utilidad

st.metric(label="Utilidad Neta Proyectada", value=f"${nueva_utilidad:,.2f}", delta=f"${cambio_utilidad:,.2f}")
