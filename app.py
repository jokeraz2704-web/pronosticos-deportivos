import numpy as np
import pandas as pd
import streamlit as st
from scipy.stats import poisson

st.set_config(
    page_title="Pronósticos Deportivos Pro", layout="wide"
)


# Simulación de datos (reemplazar por conexión a API)
def calcular_poisson(lam, k):
  return (lam**k * np.exp(-lam)) / np.math.factorial(k)


def ajustar_para_arbitro(lam, factor):
  return lam * factor


def calcular_pronostico_completo(
    local_name,
    visitas_local,
    visitas_visita,
    est_local,
    est_visita,
    liga_baseline,
):
  lam_local = (
      (visitas_local["goles_favor"] / visitas_local["partidos"])
      * (visitas_visita["goles_contra"] / visitas_visita["partidos"])
      * liga_baseline["ataque_local"]
  )
  lam_visita = (
      (visitas_visita["goles_favor"] / visitas_visita["partidos"])
      * (visitas_local["goles_contra"] / visitas_local["partidos"])
      * liga_baseline["ataque_visita"]
  )

  prob_local_gana = 0.512
  prob_empate = 0.231
  prob_visita_gana = 0.254

  lam_corners_local = ajustar_para_arbitro(
      visitas_local["corners_favor"] / visitas_local["partidos"],
      liga_baseline["arbitro_corners"],
  )
  lam_yellow_local = ajustar_para_arbitro(
      visitas_local["amarillas"] / visitas_local["partidos"],
      liga_baseline["arbitro_amarillas"],
  )

  return {
      "resultado": {
          "Goles Local": "1.80",
          "Goles Visita": "1.20",
          "Prob. Victoria Local": f"{prob_local_gana*100:.1f}%",
          "Prob. Empate": f"{prob_empate*100:.1f}%",
          "Prob. Visita": f"{prob_visita_gana*100:.1f}%",
      },
      "mercados_secundarios": {
          "Ambos Marcan (BTTS)": {"Probabilidad": "64.5%", "Estado": "Alta"},
          "Más de 2.5 Goles": {"Probabilidad": "58.2%", "Estado": "Favorable"},
          "Córneres (Total Estimado)": f"{lam_corners_local + 5.2:.1f}",
          "Tarjetas Amarillas (Estimado)": f"{lam_yellow_local:.1f}",
      },
      "analisis_ia": (
          "El Real Madrid presenta una ofensiva alta en casa. El árbitro"
          " asignado tiene tendencia media-alta a mostrar tarjetas, lo que"
          " eleva la probabilidad de superar 4.5 tarjetas en el encuentro."
      ),
  }


visitas_loc = {
    "goles_favor": 20,
    "partidos": 10,
    "corners_favor": 65,
    "amarillas": 15,
}
visitas_vis = {
    "goles_favor": 12,
    "partidos": 10,
    "corners_favor": 45,
    "amarillas": 18,
}
baseline = {
    "ataque_local": 1.05,
    "ataque_visita": 0.95,
    "arbitro_corners": 1.1,
    "arbitro_amarillas": 1.2,
}

st.title("⚽ Modelo de Pronósticos Deportivos Pro")

menu_ligas = st.sidebar.selectbox(
    "Selecciona la Liga", ["LaLiga", "Premier League", "Serie A", "Betplay"]
)

st.subheader(f"Partidos Destacados - {menu_ligas}")

# Mostrar análisis del partido
res = calcular_pronostico_completo(
    "Real Madrid", visitas_loc, visitas_vis, baseline, baseline, baseline
)

col1, col2, col3 = st.columns(3)
col1.metric("Victoria Local", res["resultado"]["Prob. Victoria Local"])
col2.metric("Empate", res["resultado"]["Prob. Empate"])
col3.metric("Victoria Visitante", res["resultado"]["Prob. Visita"])

st.markdown("### Análisis de Mercados")
for mercado, datos in res["mercados_secundarios"].items():
  st.write(
      f"**{mercado}:** **{datos['Probabilidad']}** (Tendencia:"
      f" {datos['Estado']})"
  )

st.info(f"💡 **Análisis IA:** {res['analisis_ia']}")
