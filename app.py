import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# =========================================
# CONFIGURACIÓN DE LA PÁGINA
# =========================================

st.set_page_config(
    page_title="Perceptrón Gamificado",
    layout="wide"
)

st.title("🧠 Perceptrón Gamificado")
st.markdown("""
Simulador interactivo de un perceptrón de 2 entradas + bias.

Ajusta manualmente los pesos para intentar clasificar correctamente los patrones y comprender cómo aprende una máquina.
""")

# =========================================
# ENTRADAS POSIBLES
# =========================================

entradas = [
    (0, 0),
    (0, 1),
    (1, 0),
    (1, 1)
]

# =========================================
# ETIQUETAS DESEADAS
# =========================================

st.sidebar.header("🎯 Etiquetas Deseadas")

targets = []

for i, (x1, x2) in enumerate(entradas):

    target = st.sidebar.selectbox(
        f"Salida deseada para ({x1}, {x2})",
        options=[0, 1],
        key=f"target_{i}"
    )

    targets.append(target)

# =========================================
# SLIDERS DE PESOS
# =========================================

st.sidebar.header("⚙️ Ajuste Manual de Pesos")

w1 = st.sidebar.slider(
    "Peso w1",
    min_value=-5.0,
    max_value=5.0,
    value=0.0,
    step=0.1
)

w2 = st.sidebar.slider(
    "Peso w2",
    min_value=-5.0,
    max_value=5.0,
    value=0.0,
    step=0.1
)

bias = st.sidebar.slider(
    "Bias",
    min_value=-5.0,
    max_value=5.0,
    value=0.0,
    step=0.1
)

# =========================================
# FUNCIÓN DEL PERCEPTRÓN
# =========================================

def perceptron(x1, x2, w1, w2, bias):

    suma = (x1 * w1) + (x2 * w2) + bias

    salida = 1 if suma >= 0 else 0

    return suma, salida

# =========================================
# RESULTADOS
# =========================================

st.subheader("📊 Resultados del Perceptrón")

correctos = 0

tabla_resultados = []

for i, (x1, x2) in enumerate(entradas):

    suma, salida = perceptron(x1, x2, w1, w2, bias)

    correcto = salida == targets[i]

    if correcto:
        correctos += 1

    tabla_resultados.append({
        "Entrada": f"({x1}, {x2})",
        "Suma Ponderada": round(suma, 2),
        "Salida": salida,
        "Deseado": targets[i],
        "Correcto": "✅" if correcto else "❌"
    })

st.table(tabla_resultados)

# =========================================
# CONTADOR
# =========================================

st.metric(
    label="Patrones correctamente clasificados",
    value=f"{correctos}/4"
)

# =========================================
# FRONTERA DE DECISIÓN
# =========================================

st.subheader("📈 Visualización de la Frontera de Decisión")

fig, ax = plt.subplots(figsize=(6, 6))

# Dibujar puntos
for i, (x1, x2) in enumerate(entradas):

    color = "blue" if targets[i] == 1 else "red"

    ax.scatter(
        x1,
        x2,
        color=color,
        s=200
    )

    ax.text(
        x1 + 0.03,
        x2 + 0.03,
        f"{targets[i]}",
        fontsize=12
    )

# Dibujar frontera de decisión
x = np.linspace(-0.5, 1.5, 100)

if w2 != 0:

    y = -(w1 * x + bias) / w2

    ax.plot(
        x,
        y,
        linewidth=2,
        label="Frontera de decisión"
    )

ax.set_xlim(-0.5, 1.5)
ax.set_ylim(-0.5, 1.5)

ax.set_xlabel("Entrada x1")
ax.set_ylabel("Entrada x2")

ax.grid(True)
ax.legend()

st.pyplot(fig)

# =========================================
# EXPLICACIÓN DEL MODELO
# =========================================

st.subheader("📝 Explicación Matemática")

st.markdown(f"""
El perceptrón utiliza la siguiente ecuación:

""")

st.subheader("📝 Explicación Matemática")

st.markdown("""
El perceptrón utiliza la siguiente ecuación:
""")

st.latex(r"f(x)=x_1w_1+x_2w_2+bias")

st.markdown(f"""
### Parámetros actuales

- Peso w1 = {w1}
- Peso w2 = {w2}
- Bias = {bias}

### Regla de decisión

- Si la suma ponderada es mayor o igual a 0 → salida = 1
- Si la suma ponderada es menor que 0 → salida = 0

Experimenta moviendo las perillas para intentar clasificar correctamente todos los patrones.
""")

# =========================================
# MENSAJE FINAL
# =========================================

if correctos == 4:
    st.success("🎉 ¡Lograste clasificar correctamente todos los patrones!")

else:
    st.warning("Sigue ajustando los pesos para mejorar la clasificación.")