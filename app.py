import streamlit as st
import numpy as np
import pandas as pd
from scipy.stats import poisson
import requests

# Configuración de la página
st.set_page_config(
    page_title="Pronósticos Deportivos Pro",
    layout="wide",
)

# TU CLAVE DE API
API_KEY = "d58d70bba0a446b5a23bf7f20914eb90"
API_URL = "https://api.football-data.org/v4/matches?status=SCHEDULED"

# Motor de cálculo Poisson
def calcular_pronosticos(local_g_fav, visitante_g_fav, local_cor=6.5, visitante_cor=5.8, local_tar=2.0, visitante_tar=2.0):
    lam_local = local_g_fav * 1.1
    lam_visit = visitante_g_fav * 0.9
    
    max_goles = 6
    x = np.arange(0, max_goles + 1)
    prob_l = poisson.pmf(x, lam_local)
    prob_v = poisson.pmf(x, lam_visit)
    
    matrix = np.outer(prob_l, prob_v)
    
    win_local = np.sum(np.tril(matrix, -1))
    empate = np.sum(np.diag(matrix))
    win_visitante = np.sum(np.triu(matrix, 1))
    
    over_25 = 1 - np.sum(matrix[0:3, 0:3])
    under_25 = 1 - over_25
    btts = (1 - prob_l[0]) * (1 - prob_v[0])
    
    idx_max = np.unravel_index(np.argmax(matrix), matrix.shape)
    marcador_exacto = f"{idx_max[0]}-{idx_max[1]}"
    
    exp_corners = (local_cor + visitante_cor) / 2
    exp_tarjetas = (local_tar + visitante_tar)
    
    return {
        "1": round(win_local * 100, 1),
        "X": round(empate * 100, 1),
        "2": round(win_visitante * 100, 1),
        "over_2.5": round(over_25 * 100, 1),
        "under_2.5": round(under_25 * 100, 1),
        "btts": round(btts * 100, 1),
        "marcador": marcador_exacto,
        "corners": round(exp_corners, 1),
        "tarjetas": round(exp_tarjetas, 1)
    }

# Función para consultar la API en vivo
def obtener_partidos_api():
    headers = {"X-Auth-Token": API_KEY}
    try:
        response = requests.get(API_URL, headers=headers)
        if response.status_code == 200:
            data = response.json()
            matches = data.get("matches", [])
            
            partidos_procesados = []
            for match in matches:
                liga = match.get("competition", {}).get("name", "Otra Competición")
                fecha = match.get("utcDate", "")[:10]
                local = match.get("homeTeam", {}).get("name", "Desconocido")
                visitante = match.get("awayTeam", {}).get("name", "Desconocido")
                
                # Asignamos estadísticas por defecto para el cálculo Poisson
                # (Se mantienen promedios competitivos mientras la API trae los eventos)
                stats = calcular_pronosticos(2.2, 1.8)
                
                partidos_procesados.append({
                    "liga": liga,
                    "fecha": fecha,
                    "local": local,
                    "visitante": visitante,
                    **stats
                })
            return partidos_procesados
        else:
            st.error(f"Error al conectar con la API (Código: {response.status_code})")
            return []
    except Exception as e:
        st.error(f"No se pudieron cargar los datos: {e}")
        return []

# Interfaz
st.title("⚽ Pronósticos Deportivos Pro (En Vivo)")

todos_partidos = obtener_partidos_api()

if todos_partidos:
    df_partidos = pd.DataFrame(todos_partidos)
    df_partidos["max_prob"] = df_partidos[["1", "2"]].max(axis=1)
    df_partidos = df_partidos.sort_values(by="max_prob", ascending=False)

    st.subheader(f"Partidos Próximos Ordenados por Probabilidad ({len(df_partidos)} encuentros)")
    
    for idx, row in df_partidos.iterrows():
        with st.container(border=True):
            col1, col2, col3, col4 = st.columns([2, 1, 1.5, 1.5])
            
            with col1:
                st.caption(f"🏆 {row['liga']} | Fecha: {row['fecha']}")
                st.markdown(f"**{row['local']}** vs **{row['visitante']}**")
                st.caption(f"Marcador más probable: **{row['marcador']}**")
                
            with col2:
                st.write("**Probabilidades 1X2**")
                st.write(f"1: {row['1']}% | X: {row['X']}% | 2: {row['2']}%")
                
            with col3:
                st.write("**Goles y Ambos Anotan**")
                st.write(f"📈 +2.5 Goles: {row['over_2.5']}%")
                st.write(f"🤝 Ambos Anotan: {row['btts']}%")
                
            with col4:
                st.write("**Estadísticas Esperadas**")
                st.write(f"Corneres: ~{row['corners']}")
                st.write(f"Tarjetas: ~{row['tarjetas']}")
else:
    st.info("Buscando partidos en el servidor...")
