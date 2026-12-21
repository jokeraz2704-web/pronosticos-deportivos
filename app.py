import os
import requests
import streamlit as st
import numpy as np
from datetime import datetime

# Configuración de variables de entorno para API-Football y The Odds API
API_FOOTBALL_KEY = os.getenv("API_FOOTBALL_KEY", "6e8481e8425b886597319065aef62270")
THE_ODDS_API_KEY = os.getenv("THE_ODDS_API_KEY", "TU_THE_ODDS_API_KEY")

st.set_page_config(page_title="Pronósticos Deportivos Pro", layout="wide")

st.title("⚽ Modelo de Pronósticos Deportivos Pro")

# Función para consultar API-Football
def fetch_api_football(endpoint, params=None):
    url = f"https://v3.football.api-sports.io/{endpoint}"
    headers = {"x-apisports-key": API_FOOTBALL_KEY}
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error consultando API-Football ({endpoint}): {e}")
        return None

# Modelo matemático simple de Poisson para estimar ganador
def calcular_pronostico(home_goals_avg, away_goals_avg):
    from scipy.stats import poisson
    
    home_prob = 0
    draw_prob = 0
    away_prob = 0
    
    # Calcular probabilidades para marcadores del 0 al 5
    for i in range(6):
        for j in range(6):
            prob = poisson.pmf(i, home_goals_avg) * poisson.pmf(j, away_goals_avg)
            if i > j:
                home_prob += prob
            elif i == j:
                draw_prob += prob
            else:
                away_prob += prob
                
    total = home_prob + draw_prob + away_prob
    if total == 0:
        return 33.3, 33.3, 33.3
    return (home_prob/total)*100, (draw_prob/total)*100, (away_prob/total)*100

st.write("---")
st.header("📅 Partidos de Hoy y Pronósticos")

today = datetime.now().strftime("%Y-%m-%d")

with st.spinner("Cargando partidos y calculando pronósticos..."):
    fixtures_data = fetch_api_football("fixtures", params={"date": today})

if fixtures_data and "response" in fixtures_data and fixtures_data["response"]:
    for match in fixtures_data["response"]:
        home_team = match["teams"]["home"]["name"]
        away_team = match["teams"]["away"]["name"]
        status_long = match["fixture"]["status"]["long"]
        
        # Simulamos un promedio de goles basado en fuerza estándar 
        # (puedes ajustarlo después con estadísticas reales)
        home_prob, draw_prob, away_prob = calcular_pronostico(1.5, 1.2)
        
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            st.write(f"**{home_team}** vs **{away_team}**")
            st.caption(f"Estado: {status_long}")
        with col2:
            st.metric("Local", f"{home_prob:.1f}%")
        with col3:
            st.metric("Visitante", f"{away_prob:.1f}%")
        st.write("---")
else:
    st.info("No se encontraron partidos programados para hoy o hubo un problema al conectar con la API.")
