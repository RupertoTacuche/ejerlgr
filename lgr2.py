import streamlit as st
import numpy as np
import plotly.graph_objects as go

# Configuración de la página de Streamlit
st.set_page_config(page_title="Interactivos LGR", layout="centered")

st.title("Análisis del Lugar Geométrico de las Raíces (LGR)")
st.markdown(r"**Función de Transferencia:** $G(s) = \frac{K}{s(s^2 + s + 1)(s+2)}$")

# 1. Parámetros interactivos en la barra lateral
st.sidebar.header("Configuración de Ganancia")

# Slider para variar K en tiempo real
k_actual = st.sidebar.slider(
    "Valor actual de K", 
    min_value=0.0, 
    max_value=12.0, 
    value=1.0, 
    step=0.05
)

# 2. Cálculo matemático de todo el LGR (Fondo estático morado)
valores_k_lgr = np.linspace(0.001, 12, 400)
ramas_reales = [[], [], [], []]

for k in valores_k_lgr:
    # Coeficientes de s^4 + 3s^3 + 3s^2 + 2s + K = 0
    raices = np.roots([1, 3, 3, 2, k])
    raices = sorted(raices, key=lambda r: (r.real, r.imag))
    for i in range(4):
        ramas_reales[i].append(raices[i])

# 3. Cálculo de la posición de los polos para el K actual seleccionado
raices_actuales = np.roots([1, 3, 3, 2, k_actual])

# 4. Construcción de la gráfica interactiva con Plotly
fig = go.Figure()

# Dibujar las líneas de la rejilla de los ejes principales (Real e Imaginario)
#fig.add_shape(type="line", xmin=-3, xmax=3, ymin=0, ymax=0, line=dict(color="white", width=1.5))
#fig.add_shape(type="line", xmin=0, xmax=0, ymin=-3, ymax=3, line=dict(color="white", width=1.5))
# --- REEMPLAZA LAS LÍNEAS 41 Y 42 CON ESTO ---

# Eje Real (Línea horizontal que va desde X=-3 hasta X=3, clavada en Y=0)
fig.add_shape(type="line", x0=-3, x1=3, y0=0, y1=0, line=dict(color="white", width=1.5))

# Eje Imaginario (Línea vertical que va desde Y=-3 hasta Y=3, clavada en X=0)
fig.add_shape(type="line", x0=0, x1=0, y0=-3, y1=3, line=dict(color="white", width=1.5))
# Graficar las ramas completas del LGR (Trayectorias de fondo)
for i in range(4):
    real_parts = [r.real for r in ramas_reales[i]]
    imag_parts = [r.imag for r in ramas_reales[i]]
    fig.add_trace(go.Scatter(
        x=real_parts, y=imag_parts,
        mode='lines',
        line=dict(color='#9b5de5', width=2),
        name=f"Rama {i+1}",
        hoverinfo='skip',
        showlegend=False
    ))

# Graficar los polos móviles para el K actual seleccionado (Puntos naranjas)
fig.add_trace(go.Scatter(
    x=[r.real for r in raices_actuales],
    y=[r.imag for r in raices_actuales],
    mode='markers',
    marker=dict(color='#ff9f1c', size=12, symbol='circle', line=dict(color='white', width=1)),
    name=f"Polos en K = {k_actual:.2f}",
    hovertemplate="<b>Polo Lazo Cerrado</b><br>" +
                  "Real: %{x:.3f}<br>" +
                  "Imag: %{y:.3Fi}<br>" +
                  "<extra></extra>"
))

# Polos iniciales en lazo abierto (K=0) marcados con una 'X' roja fija
polos_la = [0, -2, -0.5 + np.sqrt(3)/2*1j, -0.5 - np.sqrt(3)/2*1j]
fig.add_trace(go.Scatter(
    x=[p.real for p in polos_la],
    y=[p.imag for p in polos_la],
    mode='markers',
    marker=dict(color='#e63946', size=10, symbol='x'),
    name="Polos LA (K=0)"
))

# Configuración estética del plano complejo
fig.update_layout(
    template="plotly_dark",
    xaxis=dict(title="Eje Real (σ)", range=[-3, 2], zeroline=False, gridcolor='rgba(255,255,255,0.1)'),
    yaxis=dict(title="Eje Imaginario (jω)", range=[-2.5, 2.5], zeroline=False, gridcolor='rgba(255,255,255,0.1)'),
    width=650,
    height=550,
    showlegend=True,
    legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
)

# Mostrar la gráfica en Streamlit
st.plotly_chart(fig, use_container_width=True)

# Cuadro informativo dinámico de estabilidad
polos_en_derecha = any(r.real > 1e-5 for r in raices_actuales)
st.subheader("Estado del Sistema")
if polos_en_derecha:
    st.error(f"🔴 Sistema INESTABLE para K = {k_actual:.2f}. Al menos un polo cruzó al semiplano derecho.")
else:
    st.success(f"🟢 Sistema ESTABLE para K = {k_actual:.2f}. Todos los polos están en el semiplano izquierdo.")