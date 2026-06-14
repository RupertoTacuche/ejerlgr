import streamlit as st
import numpy as np
import plotly.graph_objects as go

# Configuración de la página (Mantenemos layout centered para móviles)
st.set_page_config(page_title="LGR Interactivo", layout="centered")

st.title("Análisis del LGR")
st.markdown(r"**Ecuación:** $G(s) = \frac{K}{s(s^2 + s + 1)(s+2)}$")

# --- OPTIMIZACIÓN MÓVIL: CONTROL EN LA PÁGINA PRINCIPAL ---
st.markdown("### Ajusta la Ganancia")
k_actual = st.slider(
    "Valor de K", 
    min_value=0.0, 
    max_value=12.0, 
    value=1.0, 
    step=0.05
)

# Cálculo matemático del LGR (Fondo estático morado)
valores_k_lgr = np.linspace(0.001, 12, 400)
ramas_reales = [[], [], [], []]

for k in valores_k_lgr:
    raices = np.roots([1, 3, 3, 2, k])
    raices = sorted(raices, key=lambda r: (r.real, r.imag))
    for i in range(4):
        ramas_reales[i].append(raices[i])

# Cálculo de la posición de los polos para el K actual
raices_actuales = np.roots([1, 3, 3, 2, k_actual])

# Construcción de la gráfica interactiva con Plotly
fig = go.Figure()

# Ejes principales
fig.add_shape(type="line", x0=-3, x1=3, y0=0, y1=0, line=dict(color="white", width=1.5))
fig.add_shape(type="line", x0=0, x1=0, y0=-3, y1=3, line=dict(color="white", width=1.5))

# Graficar las ramas completas del LGR
for i in range(4):
    real_parts = [r.real for r in ramas_reales[i]]
    imag_parts = [r.imag for r in ramas_reales[i]]
    fig.add_trace(go.Scatter(
        x=real_parts, y=imag_parts,
        mode='lines',
        line=dict(color='#9b5de5', width=2),
        showlegend=False,
        hoverinfo='skip'
    ))

# Graficar los polos móviles (K actual)
fig.add_trace(go.Scatter(
    x=[r.real for r in raices_actuales],
    y=[r.imag for r in raices_actuales],
    mode='markers',
    marker=dict(color='#ff9f1c', size=10, symbol='circle', line=dict(color='white', width=1)),
    name=f"Polos (K={k_actual:.2f})",
    hovertemplate="Real: %{x:.2f}<br>Imag: %{y:.2f}i<extra></extra>"
))

# Polos iniciales en lazo abierto (K=0)
polos_la = [0, -2, -0.5 + np.sqrt(3)/2*1j, -0.5 - np.sqrt(3)/2*1j]
fig.add_trace(go.Scatter(
    x=[p.real for p in polos_la],
    y=[p.imag for p in polos_la],
    mode='markers',
    marker=dict(color='#e63946', size=9, symbol='x'),
    name="Polos K=0"
))

# --- OPTIMIZACIÓN MÓVIL: CONFIGURACIÓN ESTÉTICA DEL ESPACIO ---
fig.update_layout(
    template="plotly_dark",
    xaxis=dict(title="Real (σ)", range=[-2.5, 1.5], zeroline=False, gridcolor='rgba(255,255,255,0.1)'),
    yaxis=dict(title="Imag (jω)", range=[-2, 2], zeroline=False, gridcolor='rgba(255,255,255,0.1)'),
    
    # Quitamos los tamaños fijos en píxeles para el ancho (width)
    # y fijamos una altura un poco menor para que quepa todo en vertical
    height=400, 
    
    # Márgenes reducidos para aprovechar cada milímetro de la pantalla del celular
    margin=dict(l=10, r=10, t=10, b=10),
    
    # Colocamos la leyenda abajo de manera horizontal para no robar espacio a los lados
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=-0.3,
        xanchor="center",
        x=0.5
    )
)

# Mostrar la gráfica permitiendo que use el contenedor responsivo
st.plotly_chart(fig, use_container_width=True)

# Cuadro informativo dinámico de estabilidad
polos_en_derecha = any(r.real > 1e-5 for r in raices_actuales)
st.subheader("Estado del Sistema")
if polos_en_derecha:
    st.error(f"🔴 INESTABLE (K = {k_actual:.2f})")
else:
    st.success(f"🟢 ESTABLE (K = {k_actual:.2f})")