import streamlit as st
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from scipy.stats import poisson

st.set_page_config(
    page_title="Predicción de Partidos",
    layout="wide",
)
st.title(
    "⚽ Modelo de Pronósticos Deportivos"
)

st.sidebar.header(
    "Configuración del Partido"
)
l_goals = st.sidebar.number_input(
    "Goles Local (Promedio)", value=1.8, step=0.1
)
v_goals = st.sidebar.number_input(
    "Goles Visitante (Promedio)", value=1.2, step=0.1
)

# Cálculo básico de Poisson
lam_l = l_goals
lam_v = v_goals

x = np.arange(0, 7)
prob_l = poisson.pmf(x, lam_l)
prob_v = poisson.pmf(x, lam_v)

matrix_prob = np.outer(prob_l, prob_v)
win_l = np.sum(np.tril(matrix_prob, -1))
draw = np.sum(np.diag(matrix_prob))
win_v = np.sum(np.triu(matrix_prob, 1))

col1, col2, col3 = st.columns(3)
col1.metric("Victoria Local", f"{win_l*100:.1f}%")
col2.metric("Empate", f"{draw*100:.1f}%")
col3.metric("Victoria Visitante", f"{win_v*100:.1f}%")

fig, ax = plt.subplots(figsize=(6, 4))
ax.imshow(matrix_prob, cmap="Blues")
ax.set_title(
    "Matriz de Probabilidades de Marcador Exacto"
)
ax.set_xlabel("Goles Visitante")
ax.set_ylabel("Goles Local")
st.pyplot(fig)